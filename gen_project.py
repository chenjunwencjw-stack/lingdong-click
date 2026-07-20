#!/usr/bin/env python3
"""Generate PathCopy.xcodeproj/project.pbxproj (Finder Sync Extension version)."""

import os
import uuid


def gen_id():
    return uuid.uuid4().hex[:24].upper()


PROJ_ID = gen_id()
MAIN_GROUP = gen_id()
PRODUCTS_GROUP = gen_id()
APP_GROUP = gen_id()
EXT_GROUP = gen_id()
SHARED_GROUP = gen_id()
ASSETS_GROUP = gen_id()
CONFIG_LIST_PROJECT = gen_id()
CONFIG_LIST_APP = gen_id()
CONFIG_LIST_EXT = gen_id()
APP_DEBUG_CFG = gen_id()
APP_RELEASE_CFG = gen_id()
EXT_DEBUG_CFG = gen_id()
EXT_RELEASE_CFG = gen_id()
PROJ_DEBUG_CFG = gen_id()
PROJ_RELEASE_CFG = gen_id()
APP_TARGET = gen_id()
EXT_TARGET = gen_id()
APP_INFO_PLIST = gen_id()
APP_ENTITLEMENTS = gen_id()
EXT_INFO_PLIST = gen_id()
EXT_ENTITLEMENTS = gen_id()
APP_PRODUCT = gen_id()
EXT_PRODUCT = gen_id()
APP_SOURCES_PHASE = gen_id()
APP_FRAMEWORKS_PHASE = gen_id()
APP_RESOURCES_PHASE = gen_id()
APP_COPY_FILES_PHASE = gen_id()
EXT_SOURCES_PHASE = gen_id()
EXT_FRAMEWORKS_PHASE = gen_id()
EXT_RESOURCES_PHASE = gen_id()
APP_EXTENSION_DEP = gen_id()
APP_DEP_PROXY = gen_id()

sources = {
    'PathCopy/AppDelegate.swift': (gen_id(), gen_id()),
    'PathCopy/SettingsWindowController.swift': (gen_id(), gen_id()),
    'PathCopyFinderExtension/FinderSync.swift': (gen_id(), gen_id()),
    'Shared/SharedConstants.swift': (gen_id(), gen_id(), gen_id(), gen_id()),
    'Shared/PathFormatter.swift': (gen_id(), gen_id(), gen_id(), gen_id()),
}

ASSETS_REF = gen_id()
ASSETS_BUILD_FILE = gen_id()
EXT_APPEX_BUILD_FILE = gen_id()

s = sources

pbxproj = f"""// !$*UTF8*$!
{{
	archiveVersion = 1;
	classes = {{
	}};
	objectVersion = 77;
	objects = {{

/* Begin PBXBuildFile section */
		{ASSETS_BUILD_FILE} /* Assets.xcassets in Resources */ = {{isa = PBXBuildFile; fileRef = {ASSETS_REF} /* Assets.xcassets */; }};
		{EXT_APPEX_BUILD_FILE} /* PathCopyFinderExtension.appex in CopyFiles */ = {{isa = PBXBuildFile; fileRef = {EXT_PRODUCT} /* PathCopyFinderExtension.appex */; settings = {{ATTRIBUTES = (RemoveHeadersOnCopy, ); }}; }};
		{s['PathCopy/AppDelegate.swift'][1]} /* AppDelegate.swift in Sources */ = {{isa = PBXBuildFile; fileRef = {s['PathCopy/AppDelegate.swift'][0]} /* AppDelegate.swift */; }};
		{s['PathCopy/SettingsWindowController.swift'][1]} /* SettingsWindowController.swift in Sources */ = {{isa = PBXBuildFile; fileRef = {s['PathCopy/SettingsWindowController.swift'][0]} /* SettingsWindowController.swift */; }};
		{s['PathCopyFinderExtension/FinderSync.swift'][1]} /* FinderSync.swift in Sources */ = {{isa = PBXBuildFile; fileRef = {s['PathCopyFinderExtension/FinderSync.swift'][0]} /* FinderSync.swift */; }};
		{s['Shared/SharedConstants.swift'][1]} /* SharedConstants.swift in Sources */ = {{isa = PBXBuildFile; fileRef = {s['Shared/SharedConstants.swift'][0]} /* SharedConstants.swift */; }};
		{s['Shared/SharedConstants.swift'][3]} /* SharedConstants.swift in Sources */ = {{isa = PBXBuildFile; fileRef = {s['Shared/SharedConstants.swift'][0]} /* SharedConstants.swift */; }};
		{s['Shared/PathFormatter.swift'][1]} /* PathFormatter.swift in Sources */ = {{isa = PBXBuildFile; fileRef = {s['Shared/PathFormatter.swift'][0]} /* PathFormatter.swift */; }};
		{s['Shared/PathFormatter.swift'][3]} /* PathFormatter.swift in Sources */ = {{isa = PBXBuildFile; fileRef = {s['Shared/PathFormatter.swift'][0]} /* PathFormatter.swift */; }};
/* End PBXBuildFile section */

/* Begin PBXCopyFilesBuildPhase section */
		{APP_COPY_FILES_PHASE} /* CopyFiles */ = {{
			isa = PBXCopyFilesBuildPhase;
			buildActionMask = 2147483647;
			dstPath = "";
			dstSubfolderSpec = 13;
			files = (
				{EXT_APPEX_BUILD_FILE} /* PathCopyFinderExtension.appex in CopyFiles */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		}};
/* End PBXCopyFilesBuildPhase section */

/* Begin PBXFileReference section */
		{APP_PRODUCT} /* 灵动点击复制路径.app */ = {{isa = PBXFileReference; explicitFileType = wrapper.application; includeInIndex = 0; path = "灵动点击复制路径.app"; sourceTree = BUILT_PRODUCTS_DIR; }};
		{EXT_PRODUCT} /* PathCopyFinderExtension.appex */ = {{isa = PBXFileReference; explicitFileType = "wrapper.app-extension"; includeInIndex = 0; path = PathCopyFinderExtension.appex; sourceTree = BUILT_PRODUCTS_DIR; }};
		{APP_INFO_PLIST} /* Info.plist */ = {{isa = PBXFileReference; lastKnownFileType = text.plist.xml; path = Info.plist; sourceTree = "<group>"; }};
		{APP_ENTITLEMENTS} /* PathCopy.entitlements */ = {{isa = PBXFileReference; lastKnownFileType = text.plist.entitlements; path = PathCopy.entitlements; sourceTree = "<group>"; }};
		{EXT_INFO_PLIST} /* Info.plist */ = {{isa = PBXFileReference; lastKnownFileType = text.plist.xml; path = Info.plist; sourceTree = "<group>"; }};
		{EXT_ENTITLEMENTS} /* PathCopyFinderExtension.entitlements */ = {{isa = PBXFileReference; lastKnownFileType = text.plist.entitlements; path = PathCopyFinderExtension.entitlements; sourceTree = "<group>"; }};
		{ASSETS_REF} /* Assets.xcassets */ = {{isa = PBXFileReference; lastKnownFileType = folder.assetcatalog; path = Assets.xcassets; sourceTree = "<group>"; }};
		{s['PathCopy/AppDelegate.swift'][0]} /* AppDelegate.swift */ = {{isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = AppDelegate.swift; sourceTree = "<group>"; }};
		{s['PathCopy/SettingsWindowController.swift'][0]} /* SettingsWindowController.swift */ = {{isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = SettingsWindowController.swift; sourceTree = "<group>"; }};
		{s['PathCopyFinderExtension/FinderSync.swift'][0]} /* FinderSync.swift */ = {{isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = FinderSync.swift; sourceTree = "<group>"; }};
		{s['Shared/SharedConstants.swift'][0]} /* SharedConstants.swift */ = {{isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = SharedConstants.swift; sourceTree = "<group>"; }};
		{s['Shared/PathFormatter.swift'][0]} /* PathFormatter.swift */ = {{isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = PathFormatter.swift; sourceTree = "<group>"; }};
/* End PBXFileReference section */

/* Begin PBXFrameworksBuildPhase section */
		{APP_FRAMEWORKS_PHASE} /* Frameworks */ = {{
			isa = PBXFrameworksBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			runOnlyForDeploymentPostprocessing = 0;
		}};
		{EXT_FRAMEWORKS_PHASE} /* Frameworks */ = {{
			isa = PBXFrameworksBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			runOnlyForDeploymentPostprocessing = 0;
		}};
/* End PBXFrameworksBuildPhase section */

/* Begin PBXGroup section */
		{MAIN_GROUP} = {{
			isa = PBXGroup;
			children = (
				{APP_GROUP} /* PathCopy */,
				{EXT_GROUP} /* PathCopyFinderExtension */,
				{SHARED_GROUP} /* Shared */,
				{PRODUCTS_GROUP} /* Products */,
			);
			sourceTree = "<group>";
		}};
		{PRODUCTS_GROUP} /* Products */ = {{
			isa = PBXGroup;
			children = (
				{APP_PRODUCT} /* 灵动点击复制路径.app */,
				{EXT_PRODUCT} /* PathCopyFinderExtension.appex */,
			);
			name = Products;
			sourceTree = BUILT_PRODUCTS_DIR;
		}};
		{APP_GROUP} /* PathCopy */ = {{
			isa = PBXGroup;
			children = (
				{s['PathCopy/AppDelegate.swift'][0]} /* AppDelegate.swift */,
				{s['PathCopy/SettingsWindowController.swift'][0]} /* SettingsWindowController.swift */,
				{APP_INFO_PLIST} /* Info.plist */,
				{APP_ENTITLEMENTS} /* PathCopy.entitlements */,
				{ASSETS_REF} /* Assets.xcassets */,
			);
			path = PathCopy;
			sourceTree = "<group>";
		}};
		{EXT_GROUP} /* PathCopyFinderExtension */ = {{
			isa = PBXGroup;
			children = (
				{s['PathCopyFinderExtension/FinderSync.swift'][0]} /* FinderSync.swift */,
				{EXT_INFO_PLIST} /* Info.plist */,
				{EXT_ENTITLEMENTS} /* PathCopyFinderExtension.entitlements */,
			);
			path = PathCopyFinderExtension;
			sourceTree = "<group>";
		}};
		{SHARED_GROUP} /* Shared */ = {{
			isa = PBXGroup;
			children = (
				{s['Shared/SharedConstants.swift'][0]} /* SharedConstants.swift */,
				{s['Shared/PathFormatter.swift'][0]} /* PathFormatter.swift */,
			);
			path = Shared;
			sourceTree = "<group>";
		}};
/* End PBXGroup section */

/* Begin PBXNativeTarget section */
		{APP_TARGET} /* 灵动点击复制路径 */ = {{
			isa = PBXNativeTarget;
			buildConfigurationList = {CONFIG_LIST_APP} /* Build configuration list for PBXNativeTarget "灵动点击复制路径" */;
			buildPhases = (
				{APP_SOURCES_PHASE} /* Sources */,
				{APP_FRAMEWORKS_PHASE} /* Frameworks */,
				{APP_RESOURCES_PHASE} /* Resources */,
				{APP_COPY_FILES_PHASE} /* CopyFiles */,
			);
			buildRules = (
			);
			dependencies = (
				{APP_EXTENSION_DEP} /* PBXTargetDependency */,
			);
			name = "灵动点击复制路径";
			packageProductDependencies = (
			);
			productName = "灵动点击复制路径";
			productReference = {APP_PRODUCT} /* 灵动点击复制路径.app */;
			productType = "com.apple.product-type.application";
		}};
		{EXT_TARGET} /* PathCopyFinderExtension */ = {{
			isa = PBXNativeTarget;
			buildConfigurationList = {CONFIG_LIST_EXT} /* Build configuration list for PBXNativeTarget "PathCopyFinderExtension" */;
			buildPhases = (
				{EXT_SOURCES_PHASE} /* Sources */,
				{EXT_FRAMEWORKS_PHASE} /* Frameworks */,
				{EXT_RESOURCES_PHASE} /* Resources */,
			);
			buildRules = (
			);
			dependencies = (
			);
			name = PathCopyFinderExtension;
			packageProductDependencies = (
			);
			productName = PathCopyFinderExtension;
			productReference = {EXT_PRODUCT} /* PathCopyFinderExtension.appex */;
			productType = "com.apple.product-type.app-extension";
		}};
/* End PBXNativeTarget section */

/* Begin PBXProject section */
		{PROJ_ID} /* Project object */ = {{
			isa = PBXProject;
			attributes = {{
				BuildIndependentTargetsInParallel = 1;
				LastSwiftUpdateCheck = 1500;
				LastUpgradeCheck = 1500;
				TargetAttributes = {{
					{APP_TARGET} = {{
						CreatedOnToolsVersion = 15.0;
					}};
					{EXT_TARGET} = {{
						CreatedOnToolsVersion = 15.0;
					}};
				}};
			}};
			buildConfigurationList = {CONFIG_LIST_PROJECT} /* Build configuration list for PBXProject "PathCopy" */;
			compatibilityVersion = "Xcode 14.0";
			developmentRegion = en;
			hasScannedForEncodings = 0;
			knownRegions = (
				Base,
				en,
			);
			mainGroup = {MAIN_GROUP};
			preferredProjectName = PathCopy;
			productRefGroup = {PRODUCTS_GROUP} /* Products */;
			projectDirPath = "";
			projectRoot = "";
			targets = (
				{APP_TARGET} /* 灵动点击复制路径 */,
				{EXT_TARGET} /* PathCopyFinderExtension */,
			);
		}};
/* End PBXProject section */

/* Begin PBXResourcesBuildPhase section */
		{APP_RESOURCES_PHASE} /* Resources */ = {{
			isa = PBXResourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
				{ASSETS_BUILD_FILE} /* Assets.xcassets in Resources */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		}};
		{EXT_RESOURCES_PHASE} /* Resources */ = {{
			isa = PBXResourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			runOnlyForDeploymentPostprocessing = 0;
		}};
/* End PBXResourcesBuildPhase section */

/* Begin PBXSourcesBuildPhase section */
		{APP_SOURCES_PHASE} /* Sources */ = {{
			isa = PBXSourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
				{s['PathCopy/AppDelegate.swift'][1]} /* AppDelegate.swift in Sources */,
				{s['PathCopy/SettingsWindowController.swift'][1]} /* SettingsWindowController.swift in Sources */,
				{s['Shared/SharedConstants.swift'][1]} /* SharedConstants.swift in Sources */,
				{s['Shared/PathFormatter.swift'][1]} /* PathFormatter.swift in Sources */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		}};
		{EXT_SOURCES_PHASE} /* Sources */ = {{
			isa = PBXSourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
				{s['PathCopyFinderExtension/FinderSync.swift'][1]} /* FinderSync.swift in Sources */,
				{s['Shared/SharedConstants.swift'][3]} /* SharedConstants.swift in Sources */,
				{s['Shared/PathFormatter.swift'][3]} /* PathFormatter.swift in Sources */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		}};
/* End PBXSourcesBuildPhase section */

/* Begin PBXTargetDependency section */
		{APP_EXTENSION_DEP} /* PBXTargetDependency */ = {{
			isa = PBXTargetDependency;
			target = {EXT_TARGET} /* PathCopyFinderExtension */;
			targetProxy = {APP_DEP_PROXY} /* PBXContainerItemProxy */;
		}};
/* End PBXTargetDependency section */

/* Begin PBXContainerItemProxy section */
		{APP_DEP_PROXY} /* PBXContainerItemProxy */ = {{
			isa = PBXContainerItemProxy;
			containerPortal = {PROJ_ID} /* Project object */;
			proxyType = 1;
			remoteGlobalIDString = {EXT_TARGET};
			remoteInfo = PathCopyFinderExtension;
		}};
/* End PBXContainerItemProxy section */

/* Begin XCBuildConfiguration section */
		{APP_DEBUG_CFG} /* Debug */ = {{
			isa = XCBuildConfiguration;
			buildSettings = {{
				ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon;
				CODE_SIGN_ENTITLEMENTS = PathCopy/PathCopy.entitlements;
				CODE_SIGN_IDENTITY = "-";
				CODE_SIGN_STYLE = Manual;
				COMBINE_HIDPI_IMAGES = YES;
				CURRENT_PROJECT_VERSION = 3;
				DEBUG_INFORMATION_FORMAT = dwarf;
				ENABLE_HARDENED_RUNTIME = YES;
				GENERATE_INFOPLIST_FILE = NO;
				INFOPLIST_FILE = PathCopy/Info.plist;
				LD_RUNPATH_SEARCH_PATHS = (
					"$(inherited)",
					"@executable_path/../Frameworks",
				);
				MACOSX_DEPLOYMENT_TARGET = 13.0;
				MARKETING_VERSION = 1.2;
				PRODUCT_BUNDLE_IDENTIFIER = com.lingdongcopy;
				PRODUCT_NAME = "灵动点击复制路径";
				SWIFT_EMIT_LOC_STRINGS = YES;
				SWIFT_VERSION = 5.0;
			}};
			name = Debug;
		}};
		{APP_RELEASE_CFG} /* Release */ = {{
			isa = XCBuildConfiguration;
			buildSettings = {{
				ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon;
				CODE_SIGN_ENTITLEMENTS = PathCopy/PathCopy.entitlements;
				CODE_SIGN_IDENTITY = "-";
				CODE_SIGN_STYLE = Manual;
				COMBINE_HIDPI_IMAGES = YES;
				CURRENT_PROJECT_VERSION = 3;
				DEBUG_INFORMATION_FORMAT = "dwarf-with-dsym";
				ENABLE_HARDENED_RUNTIME = YES;
				GENERATE_INFOPLIST_FILE = NO;
				INFOPLIST_FILE = PathCopy/Info.plist;
				LD_RUNPATH_SEARCH_PATHS = (
					"$(inherited)",
					"@executable_path/../Frameworks",
				);
				MACOSX_DEPLOYMENT_TARGET = 13.0;
				MARKETING_VERSION = 1.2;
				PRODUCT_BUNDLE_IDENTIFIER = com.lingdongcopy;
				PRODUCT_NAME = "灵动点击复制路径";
				SWIFT_EMIT_LOC_STRINGS = YES;
				SWIFT_VERSION = 5.0;
			}};
			name = Release;
		}};
		{EXT_DEBUG_CFG} /* Debug */ = {{
			isa = XCBuildConfiguration;
			buildSettings = {{
				CODE_SIGN_ENTITLEMENTS = PathCopyFinderExtension/PathCopyFinderExtension.entitlements;
				CODE_SIGN_IDENTITY = "-";
				CODE_SIGN_STYLE = Manual;
				CURRENT_PROJECT_VERSION = 3;
				DEBUG_INFORMATION_FORMAT = dwarf;
				ENABLE_HARDENED_RUNTIME = YES;
				GENERATE_INFOPLIST_FILE = NO;
				INFOPLIST_FILE = PathCopyFinderExtension/Info.plist;
				LD_RUNPATH_SEARCH_PATHS = (
					"$(inherited)",
					"@executable_path/../Frameworks",
					"@executable_path/../../../../Frameworks",
				);
				MACOSX_DEPLOYMENT_TARGET = 13.0;
				MARKETING_VERSION = 1.2;
				PRODUCT_BUNDLE_IDENTIFIER = com.lingdongcopy.finderext;
				PRODUCT_NAME = "$(TARGET_NAME)";
				SWIFT_EMIT_LOC_STRINGS = YES;
				SWIFT_VERSION = 5.0;
			}};
			name = Debug;
		}};
		{EXT_RELEASE_CFG} /* Release */ = {{
			isa = XCBuildConfiguration;
			buildSettings = {{
				CODE_SIGN_ENTITLEMENTS = PathCopyFinderExtension/PathCopyFinderExtension.entitlements;
				CODE_SIGN_IDENTITY = "-";
				CODE_SIGN_STYLE = Manual;
				CURRENT_PROJECT_VERSION = 3;
				DEBUG_INFORMATION_FORMAT = "dwarf-with-dsym";
				ENABLE_HARDENED_RUNTIME = YES;
				GENERATE_INFOPLIST_FILE = NO;
				INFOPLIST_FILE = PathCopyFinderExtension/Info.plist;
				LD_RUNPATH_SEARCH_PATHS = (
					"$(inherited)",
					"@executable_path/../Frameworks",
					"@executable_path/../../../../Frameworks",
				);
				MACOSX_DEPLOYMENT_TARGET = 13.0;
				MARKETING_VERSION = 1.2;
				PRODUCT_BUNDLE_IDENTIFIER = com.lingdongcopy.finderext;
				PRODUCT_NAME = "$(TARGET_NAME)";
				SWIFT_EMIT_LOC_STRINGS = YES;
				SWIFT_VERSION = 5.0;
			}};
			name = Release;
		}};
		{PROJ_DEBUG_CFG} /* Debug */ = {{
			isa = XCBuildConfiguration;
			buildSettings = {{
				ALWAYS_SEARCH_USER_PATHS = NO;
				CLANG_ANALYZER_NONNULL = YES;
				CLANG_ENABLE_MODULES = YES;
				CLANG_ENABLE_OBJC_ARC = YES;
				CLANG_ENABLE_OBJC_WEAK = YES;
				CLANG_WARN_BOOL_CONVERSION = YES;
				CLANG_WARN_CONSTANT_CONVERSION = YES;
				CLANG_WARN_DOCUMENTATION_COMMENTS = YES;
				CLANG_WARN_EMPTY_BODY = YES;
				CLANG_WARN_ENUM_CONVERSION = YES;
				CLANG_WARN_INT_CONVERSION = YES;
				CLANG_WARN_OBJC_LITERAL_CONVERSION = YES;
				CLANG_WARN_QUOTED_INCLUDE_IN_FRAMEHEADER = YES;
				CLANG_WARN_STRICT_PROTOTYPES = YES;
				CLANG_WARN_UNREACHABLE_CODE = YES;
				DEBUG_INFORMATION_FORMAT = dwarf;
				ENABLE_STRICT_OBJC_MSGSEND = YES;
				ENABLE_TESTABILITY = YES;
				GCC_NO_COMMON_BLOCKS = YES;
				GCC_OPTIMIZATION_LEVEL = 0;
				GCC_WARN_64_TO_32_BIT_CONVERSION = YES;
				GCC_WARN_ABOUT_RETURN_TYPE = YES_ERROR;
				GCC_WARN_UNINITIALIZED_AUTOS = YES_AGGRESSIVE;
				GCC_WARN_UNUSED_FUNCTION = YES;
				GCC_WARN_UNUSED_VARIABLE = YES;
				MACOSX_DEPLOYMENT_TARGET = 13.0;
				ONLY_ACTIVE_ARCH = YES;
				SDKROOT = macosx;
				SWIFT_ACTIVE_COMPILATION_CONDITIONS = "$(inherited) DEBUG";
				SWIFT_OPTIMIZATION_LEVEL = "-Onone";
			}};
			name = Debug;
		}};
		{PROJ_RELEASE_CFG} /* Release */ = {{
			isa = XCBuildConfiguration;
			buildSettings = {{
				ALWAYS_SEARCH_USER_PATHS = NO;
				CLANG_ANALYZER_NONNULL = YES;
				CLANG_ENABLE_MODULES = YES;
				CLANG_ENABLE_OBJC_ARC = YES;
				CLANG_ENABLE_OBJC_WEAK = YES;
				CLANG_WARN_BOOL_CONVERSION = YES;
				CLANG_WARN_CONSTANT_CONVERSION = YES;
				CLANG_WARN_DOCUMENTATION_COMMENTS = YES;
				CLANG_WARN_EMPTY_BODY = YES;
				CLANG_WARN_ENUM_CONVERSION = YES;
				CLANG_WARN_INT_CONVERSION = YES;
				CLANG_WARN_OBJC_LITERAL_CONVERSION = YES;
				CLANG_WARN_QUOTED_INCLUDE_IN_FRAMEHEADER = YES;
				CLANG_WARN_STRICT_PROTOTYPES = YES;
				CLANG_WARN_UNREACHABLE_CODE = YES;
				DEBUG_INFORMATION_FORMAT = "dwarf-with-dsym";
				ENABLE_NS_ASSERTIONS = NO;
				ENABLE_STRICT_OBJC_MSGSEND = YES;
				GCC_NO_COMMON_BLOCKS = YES;
				GCC_WARN_64_TO_32_BIT_CONVERSION = YES;
				GCC_WARN_ABOUT_RETURN_TYPE = YES_ERROR;
				GCC_WARN_UNINITIALIZED_AUTOS = YES_AGGRESSIVE;
				GCC_WARN_UNUSED_FUNCTION = YES;
				GCC_WARN_UNUSED_VARIABLE = YES;
				MACOSX_DEPLOYMENT_TARGET = 13.0;
				SDKROOT = macosx;
				SWIFT_COMPILATION_MODE = wholemodule;
				VALIDATE_PRODUCT = YES;
			}};
			name = Release;
		}};
/* End XCBuildConfiguration section */

/* Begin XCConfigurationList section */
		{CONFIG_LIST_PROJECT} /* Build configuration list for PBXProject "PathCopy" */ = {{
			isa = XCConfigurationList;
			buildConfigurations = (
				{PROJ_DEBUG_CFG} /* Debug */,
				{PROJ_RELEASE_CFG} /* Release */,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		}};
		{CONFIG_LIST_APP} /* Build configuration list for PBXNativeTarget "灵动点击复制路径" */ = {{
			isa = XCConfigurationList;
			buildConfigurations = (
				{APP_DEBUG_CFG} /* Debug */,
				{APP_RELEASE_CFG} /* Release */,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		}};
		{CONFIG_LIST_EXT} /* Build configuration list for PBXNativeTarget "PathCopyFinderExtension" */ = {{
			isa = XCConfigurationList;
			buildConfigurations = (
				{EXT_DEBUG_CFG} /* Debug */,
				{EXT_RELEASE_CFG} /* Release */,
			);
			defaultConfigurationIsVisible = 0;
			defaultConfigurationName = Release;
		}};
/* End XCConfigurationList section */
	}};
	rootObject = {PROJ_ID} /* Project object */;
}}
"""

proj_dir = "/Users/chenjunwen/Downloads/keyrun-main/PathCopy/PathCopy.xcodeproj"
os.makedirs(proj_dir, exist_ok=True)

with open(os.path.join(proj_dir, "project.pbxproj"), "w") as f:
    f.write(pbxproj)

workspace_dir = os.path.join(proj_dir, "project.xcworkspace")
os.makedirs(workspace_dir, exist_ok=True)
with open(os.path.join(workspace_dir, "contents.xcworkspacedata"), "w") as f:
    f.write("""<?xml version="1.0" encoding="UTF-8"?>
<Workspace
   version = "1.0">
   <FileRef
      location = "self:">
   </FileRef>
</Workspace>
""")

print(f"Generated project.pbxproj at {proj_dir}")
