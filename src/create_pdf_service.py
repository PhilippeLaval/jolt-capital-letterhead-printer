#!/usr/bin/env python3
"""Create a macOS PDF Service workflow for JOLT CAPITAL letterhead printing.

This generates an Automator .workflow bundle that appears in the
Print > PDF dropdown menu of every application.
"""

import os
import plistlib
import stat

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)
SERVICE_NAME = "Save as JOLT CAPITAL Letterhead"
WORKFLOW_DIR = os.path.join(PROJECT_DIR, f"{SERVICE_NAME}.workflow")
CONTENTS_DIR = os.path.join(WORKFLOW_DIR, "Contents")
INSTALL_DIR = os.path.expanduser(f"~/Library/PDF Services")

PYTHON_SCRIPT_PATH = os.path.join(SCRIPT_DIR, "print_with_letterhead.py")


def create_workflow():
    os.makedirs(CONTENTS_DIR, exist_ok=True)

    # The shell command that the Automator action will run.
    # When invoked as a PDF Service, Automator passes the PDF path as $1
    # via "Get Specified Finder Items" or directly as stdin/file argument.
    # For PDF Services, the PDF file path is passed as the first argument.
    venv_python = os.path.join(PROJECT_DIR, ".venv", "bin", "python3")
    shell_script = f'''"{venv_python}" "{PYTHON_SCRIPT_PATH}" "$@"
'''

    # Automator workflow definition
    wflow = {
        "AMDefaultRecordFields": [],
        "actions": [
            {
                "action": {
                    "AMAccepts": {
                        "Container": "List",
                        "Optional": False,
                        "Types": ["com.apple.cocoa.path"],
                    },
                    "AMActionVersion": "1.0",
                    "AMApplication": ["Automator"],
                    "AMCategory": "AMCategoryUtilities",
                    "AMIconName": "Automator",
                    "AMParameterProperties": {
                        "COMMAND_STRING": {},
                        "CheckedForUserDefaultShell": {},
                        "inputMethod": {},
                        "shell": {},
                        "source": {},
                    },
                    "AMProvides": {
                        "Container": "List",
                        "Types": ["com.apple.cocoa.path"],
                    },
                    "AMRequiredResources": [],
                    "ActionBundlePath": "/System/Library/Automator/Run Shell Script.action",
                    "ActionName": "Run Shell Script",
                    "ActionParameters": {
                        "COMMAND_STRING": shell_script,
                        "CheckedForUserDefaultShell": True,
                        "inputMethod": 1,  # 1 = "as arguments"
                        "shell": "/bin/zsh",
                        "source": "",
                    },
                    "BundleIdentifier": "com.apple.RunShellScript",
                    "CFBundleVersion": "1.0",
                    "CanShowSelectedItemsWhenRun": False,
                    "CanShowWhenRun": True,
                    "Category": ["AMCategoryUtilities"],
                    "Class Name": "RunShellScriptAction",
                    "InputUUID": "00000000-0000-0000-0000-000000000000",
                    "Keywords": ["Shell", "Script", "Command", "Run"],
                    "OutputUUID": "00000000-0000-0000-0000-000000000001",
                    "UUID": "00000000-0000-0000-0000-000000000002",
                    "UnlocalizedApplications": ["Automator"],
                },
                "isViewVisible": True,
            }
        ],
        "connectors": {},
        "workflowMetaData": {
            "applicationBundleID": "com.apple.print.workflow.PDF",
            "applicationPath": "",
            "inputTypeIdentifier": "com.apple.Automator.fileSystemObject",
            "outputTypeIdentifier": "com.apple.Automator.nothing",
            "presentationMode": 0,
            "processesInput": 0,
            "uniqueID": "JOLT-CAPITAL-LETTERHEAD-PDF-SERVICE",
            "workflowTypeIdentifier": "com.apple.Automator.workflow",
        },
    }

    # Write the workflow plist
    wflow_path = os.path.join(CONTENTS_DIR, "document.wflow")
    with open(wflow_path, "wb") as f:
        plistlib.dump(wflow, f)

    # Write Info.plist for the bundle
    info_plist = {
        "CFBundleName": SERVICE_NAME,
        "CFBundleIdentifier": "com.joltcapital.letterhead-pdf-service",
        "CFBundleVersion": "1.0",
        "CFBundleShortVersionString": "1.0",
        "NSServices": [],
    }
    with open(os.path.join(CONTENTS_DIR, "Info.plist"), "wb") as f:
        plistlib.dump(info_plist, f)

    print(f"Workflow created: {WORKFLOW_DIR}")
    return WORKFLOW_DIR


def install_workflow(workflow_dir):
    os.makedirs(INSTALL_DIR, exist_ok=True)
    dest = os.path.join(INSTALL_DIR, os.path.basename(workflow_dir))

    # Remove existing installation
    if os.path.exists(dest):
        import shutil
        shutil.rmtree(dest)

    import shutil
    shutil.copytree(workflow_dir, dest)
    print(f"Installed to: {dest}")
    print(f"\nThe service '{SERVICE_NAME}' will now appear in Print > PDF dropdown.")
    return dest


if __name__ == "__main__":
    wf = create_workflow()
    install_workflow(wf)
