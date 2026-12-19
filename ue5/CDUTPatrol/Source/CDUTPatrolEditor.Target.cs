using UnrealBuildTool;

public class CDUTPatrolEditorTarget : TargetRules
{
    public CDUTPatrolEditorTarget(TargetInfo Target) : base(Target)
    {
        Type = TargetType.Editor;
        DefaultBuildSettings = BuildSettingsVersion.V5;
        IncludeOrderVersion = EngineIncludeOrderVersion.Unreal5_6;
        ExtraModuleNames.Add("CDUTPatrol");
    }
}
