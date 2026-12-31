from pyprojkit import (
    DoitConfig,
    GitHubConfig,
    PreflightWorkflowConfig,
    ProjectConfig,
    ReleaseConfig,
    ReleaseWorkflowConfig,
    RequiresPython,
    SkillConfig,
    ToolsConfig,
)

config = ProjectConfig(
    packages="scratch_pkg",
    requires_python=RequiresPython((3, 12)),
    tools=ToolsConfig(
        workflow_tool="uv",
        doit=DoitConfig(),
        release=ReleaseConfig(),
        skill=SkillConfig(),
    ),
    github=GitHubConfig(
        repo="mm21/pyprojkit-scratch-deploy-key",
        preflight_workflow=PreflightWorkflowConfig(),
        release_workflow=ReleaseWorkflowConfig(deploy_key=True),
    ),
)
