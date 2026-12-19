#include "Patrol.h"
#include "Camera/CameraActor.h"
#include "Camera/CameraComponent.h"
#include "Engine/Canvas.h"
#include "Engine/Engine.h"
#include "Engine/World.h"
#include "GameFramework/PlayerController.h"
#include "GameFramework/SpectatorPawn.h"
#include "InputCoreTypes.h"
#include "Kismet/GameplayStatics.h"
#include "Modules/ModuleManager.h"

IMPLEMENT_PRIMARY_GAME_MODULE(FDefaultGameModuleImpl, CDUTPatrol, "CDUTPatrol");

namespace Yanhu
{
    #include "Route.inl"
    static FVector Centre(double D)
    {
        constexpr int32 Num=UE_ARRAY_COUNT(Path);
        double U=FMath::Fmod(D, Length);
        if(U<0.) U+=Length;
        const int32 A=FMath::Min(Num-1,static_cast<int32>(U));
        const int32 B=(A+1)%Num;
        const double T=(U-A)/(B==0?Length-A:1.);
        return FVector(Path[A][0]*(1-T)+Path[B][0]*T, Path[A][1]*(1-T)+Path[B][1]*T, 0.03)*100.;
    }
    static FVector Along(double D)
    {
        return (Centre(D+0.85)-Centre(D-0.85)).GetSafeNormal();
    }
    static FVector LanePos(double D,double X)
    {
        return Centre(D)+FVector::CrossProduct(FVector::UpVector,Along(D))*(X*100.);
    }
    static constexpr double Lanes[]={1.5,-2.,2.4,-2.1,1.94};
    static constexpr double Leads[]={17.,31.,37.,36.,43.};
    static constexpr double Speeds[]={5.1,6.7,7.35,7.7,8.05};
}

APatrolGameMode::APatrolGameMode()
{
    HUDClass=APatrolHUD::StaticClass();
    DefaultPawnClass=ASpectatorPawn::StaticClass();
}

APatrolHUD::APatrolHUD()
{
    PrimaryActorTick.bCanEverTick=true;
    PrimaryActorTick.bStartWithTickEnabled=true;
}
AActor* APatrolHUD::FindOne(const FString& Label) const
{
    TArray<AActor*> Found;
    UGameplayStatics::GetAllActorsWithTag(GetWorld(),FName(*(FString(TEXT("CDUT_"))+Label)),Found);
    return Found.Num()?Found[0]:nullptr;
}

void APatrolHUD::BeginPlay()
{
    Super::BeginPlay();
    for(int32 I=0;I<6;++I)
    {
        AActor* B=FindOne(FString::Printf(TEXT("Bike%d"),I));
        if(!B) return;
        Bikes.Add(B);
    }
    ChaseCamera=GetWorld()->SpawnActor<ACameraActor>();
    if(!ChaseCamera || !GetOwningPlayerController())return;
    ChaseCamera->GetCameraComponent()->SetFieldOfView(82.f);
    Views.Add(ChaseCamera.Get());
    for(const TCHAR* Label : {TEXT("Lake"),TEXT("Library"),TEXT("West6"),TEXT("Overview")})
    {
        if(AActor* A=FindOne(Label)) Views.Add(A);
    }
    GetOwningPlayerController()->SetIgnoreLookInput(true);
    GetOwningPlayerController()->SetIgnoreMoveInput(true);
    OffsetYaw=Bikes[0]->GetActorRotation().Yaw-(Yanhu::Centre(1)-Yanhu::Centre(0)).Rotation().Yaw;
    Ready=true;
    StartRound();
}

void APatrolHUD::MoveBike(int32 Id,double Metres,double Lane,double Lean)
{
    FRotator Rot=Yanhu::Along(Metres).Rotation();
    Rot.Yaw+=OffsetYaw;
    Rot.Roll=Lean;
    Bikes[Id]->SetActorLocationAndRotation(Yanhu::LanePos(Metres,Lane),Rot);
}
void APatrolHUD::NextRider()
{
    if(Caught==5){Finished=true;return;}
    RiderD=DistanceM+Yanhu::Leads[Caught];
    RiderSide=Yanhu::Lanes[Caught];
    Bikes[Caught+1]->SetActorHiddenInGame(false);
    MoveBike(Caught+1,RiderD,RiderSide);
}
void APatrolHUD::StartRound()
{
    Running=Finished=false;
    Caught=ViewIndex=0;
    Elapsed=DistanceM=Side=Speed=Slow=Cooldown=0;
    for(int32 I=0;I<6;++I) Bikes[I]->SetActorHiddenInGame(I!=0);
    NextRider();
    MoveBike(0,0,0);
    UpdateCamera();
    GetOwningPlayerController()->SetViewTarget(ChaseCamera.Get());
}
void APatrolHUD::UpdateCamera()
{
    FVector Eye=Yanhu::LanePos(DistanceM-4.7,Side*.86)+FVector(0,0,309);
    FVector Aim=Yanhu::LanePos(DistanceM+6,Side*.82)+FVector(0,0,115);
    ChaseCamera->SetActorLocationAndRotation(Eye,(Aim-Eye).Rotation());
}
void APatrolHUD::Tick(float DeltaSeconds)
{
    Super::Tick(DeltaSeconds);
    APlayerController* P=GetOwningPlayerController();
    if(!Ready||!P) return;
    if(P->WasInputKeyJustPressed(EKeys::R)){StartRound();return;}
    if(P->WasInputKeyJustPressed(EKeys::V)) ViewIndex=(ViewIndex+1)%Views.Num();
    if(P->GetViewTarget()!=Views[ViewIndex].Get())P->SetViewTarget(Views[ViewIndex].Get());
    if(ViewIndex||Finished)return;
    auto Down=[P](FKey Key){return P->IsInputKeyDown(Key);};
    if(Down(EKeys::W)||Down(EKeys::Up))Running=true;
    if(!Running)return;
    const double Dt=FMath::Min(double(DeltaSeconds),0.10);
    Elapsed+=Dt;
    if(Elapsed>=90){Finished=true;return;}
    Cooldown=FMath::Max(0.,Cooldown-Dt);
    Slow=FMath::Max(0.,Slow-Dt);
    const double Turn=int(Down(EKeys::D)||Down(EKeys::Right))-int(Down(EKeys::A)||Down(EKeys::Left));
    const bool Brake=Down(EKeys::S)||Down(EKeys::Down);
    const bool Gas=Down(EKeys::W)||Down(EKeys::Up);
    const double Goal=Brake?0.:Slow>0?3.:Gas?(Down(EKeys::LeftShift)?16.7:12.1):5.7;
    Speed+=FMath::Clamp(Goal-Speed,-14.*Dt,8.*Dt);
    Side=FMath::Clamp(Side+Turn*5.6*Dt,-4.,4.);
    DistanceM+=Speed*Dt;
    RiderD+=Yanhu::Speeds[Caught]*Dt;
    if(RiderD<DistanceM-8.) RiderD=DistanceM+19.;
    double Want=Yanhu::Lanes[Caught]+.54*FMath::Sin(.92*Elapsed);
    for(const auto& Cone:Yanhu::Cones)
    {
        double Gap=FMath::Fmod(Cone[0]-DistanceM+2*Yanhu::Length+4,Yanhu::Length)-4;
        if(Cooldown<=0 && FMath::Abs(Gap)<1. && FMath::Abs(Side-Cone[1])<1.45)
        { Slow=.86; Cooldown=2.; }
        const double G=Gap+DistanceM-RiderD;
        if(G>-3. && G<13. && FMath::Abs(Want-Cone[1])<1.85) Want=Cone[1]+(Cone[1]>0?-2.22:2.22);
    }
    RiderSide+=(Want-RiderSide)*FMath::Min(1.,Dt*2.);
    MoveBike(0,DistanceM,Side,-5.*Turn);
    MoveBike(Caught+1,RiderD,RiderSide);
    if(P->WasInputKeyJustPressed(EKeys::SpaceBar) &&
       FMath::Square(RiderD-DistanceM)+FMath::Square(Side-RiderSide)<=64. &&
       FMath::Abs(Side-RiderSide)<=2.)
    {
        MoveBike(Caught+1,RiderD,RiderSide<0?-4.3:4.3);
        ++Caught;
        NextRider();
    }
    UpdateCamera();
}
void APatrolHUD::DrawHUD()
{
    Super::DrawHUD();
    if(!Canvas||!GEngine)return;
    const float S=FMath::Clamp(Canvas->SizeX/1330.f,.6f,2.f);
    const FLinearColor Gold(1,.77,.095,1),Ink(.009,.034,.069,.89);
    FString Top=TEXT("CDUT    /    YANHU     +     CAMPUS PATROL"),Bottom;
    if(!Ready) Bottom=TEXT("Open WestCampus after running BuildYanhu.py");
    else if(ViewIndex) Bottom=FString::Printf(TEXT("VIEW  %d / %d     V   Next view     R   Restart"),ViewIndex,Views.Num()-1);
    else if(Finished) Bottom=Caught==5?TEXT("Patrol complete!    5 / 5     R   Replay"):TEXT("Time is up.     R   Replay");
    else if(!Running) Bottom=TEXT("W   Start     A / D   Steer     V   Landmarks");
    else
    {
        Top=FString::Printf(TEXT("CDUT    /    %d of 5      %02d s       %.0f km/h"), Caught,static_cast<int32>(FMath::CeilToInt(90.-Elapsed)),Speed*3.6);
        const double Gap=FMath::Sqrt(FMath::Square(RiderD-DistanceM)+FMath::Square(Side-RiderSide));
        Bottom=FString::Printf(TEXT("%.1f m     %s     SHIFT  Boost     S  Brake"),Gap,
          Slow>0?TEXT("Slow down!"):FMath::Abs(Side-RiderSide)>2.?(Side<RiderSide?TEXT("Move right  >"):TEXT("<  Move left")):Gap<=8.?TEXT("SPACE   Stop rider"):TEXT("Get closer"));
    }
    DrawRect(Ink,23*S,24*S,506*S,84*S);
    DrawRect(Gold,23*S,24*S,4*S,84*S);
    DrawText(Top,Gold,44*S,36*S,GEngine->GetMediumFont(),1.35f*S);
    DrawText(Bottom,FLinearColor::White,44*S,72*S,GEngine->GetMediumFont(),1.1f*S);
}

