#pragma once
#include "CoreMinimal.h"
#include "GameFramework/GameModeBase.h"
#include "GameFramework/HUD.h"
#include "Patrol.generated.h"

class ACameraActor;
UCLASS()
class CDUTPATROL_API APatrolGameMode : public AGameModeBase
{
    GENERATED_BODY()
public:
    APatrolGameMode();
};

UCLASS()
class CDUTPATROL_API APatrolHUD : public AHUD
{
    GENERATED_BODY()
public:
    APatrolHUD();
    virtual void BeginPlay() override;
    virtual void Tick(float DeltaSeconds) override;
    virtual void DrawHUD() override;
private:
    AActor* FindOne(const FString& Label) const;
    void StartRound();
    void NextRider();
    void UpdateCamera();
    void MoveBike(int32 Id, double Metres, double Lane, double Lean = 0);
    UPROPERTY() TArray<TObjectPtr<AActor>> Bikes;
    UPROPERTY() TArray<TObjectPtr<AActor>> Views;
    UPROPERTY() TObjectPtr<ACameraActor> ChaseCamera;
    bool Ready=false, Running=false, Finished=false;
    int32 Caught=0, ViewIndex=0;
    double Elapsed=0, DistanceM=0, Side=0, Speed=0, RiderD=0, RiderSide=0, OffsetYaw=0, Slow=0, Cooldown=0;
};

