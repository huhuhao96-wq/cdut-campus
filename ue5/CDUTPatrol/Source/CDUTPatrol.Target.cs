using UnrealBuildTool;

public class CDUTPatrolTarget : TargetRules
{
    public CDUTPatrolTarget(TargetInfo Target) : base(Target)
    {
        Type = TargetType.Game;
        DefaultBuildSettings = BuildSettingsVersion.V5;
        IncludeOrderVersion = EngineIncludeOrderVersion.Unreal5_6;
        ExtraModuleNames.Add("CDUTPatrol");
    }
}
