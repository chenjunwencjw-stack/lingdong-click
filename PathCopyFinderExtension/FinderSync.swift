import Cocoa
import FinderSync

class FinderSync: FIFinderSync {

    private let pasteboard = NSPasteboard.general
    private let workbookRequestPasteboard = NSPasteboard(
        name: NSPasteboard.Name(SharedConstants.workbookRequestPasteboardName)
    )
    private let wordRequestPasteboard = NSPasteboard(
        name: NSPasteboard.Name(SharedConstants.wordRequestPasteboardName)
    )
    private let presentationRequestPasteboard = NSPasteboard(
        name: NSPasteboard.Name(SharedConstants.presentationRequestPasteboardName)
    )
    private let folderRequestPasteboard = NSPasteboard(
        name: NSPasteboard.Name(SharedConstants.folderRequestPasteboardName)
    )

    override init() {
        super.init()
        // The extension is intended to copy paths from any Finder location.
        FIFinderSyncController.default().directoryURLs = [URL(fileURLWithPath: "/")]
    }

    override func beginRequest(with context: NSExtensionContext) {
        // Finder extension entry point
    }

    override var toolbarItemName: String {
        return SharedConstants.appName
    }

    override var toolbarItemImage: NSImage {
        let image = NSImage(systemSymbolName: "doc.on.clipboard", accessibilityDescription: nil) ?? NSImage(size: NSSize(width: 16, height: 16))
        image.isTemplate = true
        return image
    }

    override var toolbarItemToolTip: String {
        return "复制路径、创建文件夹或空白 Office 文件"
    }

    override func menu(for menuKind: FIMenuKind) -> NSMenu? {
        guard menuKind == .contextualMenuForItems else {
            return nil
        }

        let menu = NSMenu(title: "")
        let copyItem = NSMenuItem(
            title: "复制绝对路径",
            action: #selector(copyAbsolutePaths(_:)),
            keyEquivalent: ""
        )
        copyItem.target = self
        menu.addItem(copyItem)

        let createExcelItem = NSMenuItem(
            title: "创建EXCLE",
            action: #selector(createBlankExcel(_:)),
            keyEquivalent: ""
        )
        createExcelItem.target = self
        menu.addItem(createExcelItem)

        let createWordItem = NSMenuItem(
            title: "创建WORD",
            action: #selector(createBlankWord(_:)),
            keyEquivalent: ""
        )
        createWordItem.target = self
        menu.addItem(createWordItem)

        let createPresentationItem = NSMenuItem(
            title: "创建PPT",
            action: #selector(createBlankPresentation(_:)),
            keyEquivalent: ""
        )
        createPresentationItem.target = self
        menu.addItem(createPresentationItem)

        let createFolderItem = NSMenuItem(
            title: "创建文件夹",
            action: #selector(createFolder(_:)),
            keyEquivalent: ""
        )
        createFolderItem.target = self
        menu.addItem(createFolderItem)

        return menu
    }

    @objc private func copyAbsolutePaths(_ sender: NSMenuItem) {
        guard let items = FIFinderSyncController.default().selectedItemURLs(),
              !items.isEmpty else {
            return
        }

        let absolutePaths = items
            .map { $0.standardizedFileURL.path }
            .sorted()
        let pathString = absolutePaths.joined(separator: "\n")

        pasteboard.clearContents()
        pasteboard.setString(pathString, forType: .string)
    }

    @objc private func createBlankExcel(_ sender: NSMenuItem) {
        postCreateRequest(
            to: workbookRequestPasteboard,
            type: SharedConstants.workbookRequestPasteboardType
        )
    }

    @objc private func createBlankWord(_ sender: NSMenuItem) {
        postCreateRequest(
            to: wordRequestPasteboard,
            type: SharedConstants.wordRequestPasteboardType
        )
    }

    @objc private func createBlankPresentation(_ sender: NSMenuItem) {
        postCreateRequest(
            to: presentationRequestPasteboard,
            type: SharedConstants.presentationRequestPasteboardType
        )
    }

    @objc private func createFolder(_ sender: NSMenuItem) {
        postCreateRequest(
            to: folderRequestPasteboard,
            type: SharedConstants.folderRequestPasteboardType
        )
    }

    private func postCreateRequest(to pasteboard: NSPasteboard, type: String) {
        guard let directory = destinationDirectory() else {
            return
        }

        pasteboard.clearContents()
        pasteboard.setString(
            "\(UUID().uuidString)\n\(directory.standardizedFileURL.path)",
            forType: NSPasteboard.PasteboardType(type)
        )
    }

    private func destinationDirectory() -> URL? {
        let controller = FIFinderSyncController.default()
        let target = controller.targetedURL() ?? controller.selectedItemURLs()?.first
        guard let target else {
            return nil
        }

        var isDirectory: ObjCBool = false
        if FileManager.default.fileExists(atPath: target.path, isDirectory: &isDirectory), isDirectory.boolValue {
            return target
        }
        return target.deletingLastPathComponent()
    }

}
