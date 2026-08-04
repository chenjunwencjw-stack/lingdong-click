import AppKit

@main
class AppDelegate: NSObject, NSApplicationDelegate {
    private static var sharedDelegate: AppDelegate?
    private var statusItem: NSStatusItem!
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
    private var lastWorkbookRequest: String?
    private var lastWordRequest: String?
    private var lastPresentationRequest: String?
    private var lastFolderRequest: String?

    static func main() {
        let application = NSApplication.shared
        let delegate = AppDelegate()
        sharedDelegate = delegate
        application.delegate = delegate
        application.run()
    }

    func applicationDidFinishLaunching(_ notification: Notification) {
        NSLog("LingdongClick host application launched")
        statusItem = NSStatusBar.system.statusItem(withLength: NSStatusItem.squareLength)
        if let button = statusItem.button {
            button.image = NSImage(systemSymbolName: "doc.on.clipboard", accessibilityDescription: SharedConstants.appName)
        }
        buildMenu()
        checkFirstLaunch()
        Timer.scheduledTimer(timeInterval: 0.5, target: self, selector: #selector(processCreationRequests), userInfo: nil, repeats: true)
    }

    private func buildMenu() {
        let menu = NSMenu()
        menu.addItem(withTitle: SharedConstants.appName, action: nil, keyEquivalent: "")
        menu.addItem(.separator())
        menu.addItem(withTitle: "使用说明", action: #selector(showUsage), keyEquivalent: "")
        menu.addItem(.separator())
        menu.addItem(withTitle: "退出 \(SharedConstants.appName)", action: #selector(quit), keyEquivalent: "q")
        statusItem.menu = menu
    }

    private func checkFirstLaunch() {
        let defaults = UserDefaults.standard
        if !defaults.bool(forKey: "hasLaunchedBefore") {
            defaults.set(true, forKey: "hasLaunchedBefore")
            showUsageAlert()
        }
    }

    @objc private func showUsage() {
        showUsageAlert()
    }

    private func showUsageAlert() {
        let alert = NSAlert()
        alert.messageText = "\(SharedConstants.appName) 已就绪"
        alert.informativeText = "在 Finder 中选中文件或文件夹，右键菜单中可选择「复制绝对路径」、「创建EXCLE」、「创建WORD」、「创建PPT」或「创建文件夹」。创建操作会在当前目录生成对应的空白文件或文件夹。\n\n首次使用如果看不到菜单，请打开系统设置 → 扩展 → 添加的扩展 → 勾选「\(SharedConstants.appName)」。"
        alert.alertStyle = .informational
        alert.addButton(withTitle: "知道了")
        alert.runModal()
    }

    @objc private func quit() {
        NSApp.terminate(nil)
    }

    @objc private func processCreationRequests() {
        processWorkbookRequest()
        processWordRequest()
        processPresentationRequest()
        processFolderRequest()
    }

    private func processWorkbookRequest() {
        guard let directoryPath = directoryPathFromNewRequest(
            on: workbookRequestPasteboard,
            type: SharedConstants.workbookRequestPasteboardType,
            lastRequest: &lastWorkbookRequest
        ) else {
            return
        }

        do {
            let workbookURL = try BlankWorkbookWriter.create(in: URL(fileURLWithPath: directoryPath, isDirectory: true))
            NSLog("Created blank workbook at %@", workbookURL.path)
        } catch {
            NSLog("Failed to create blank workbook in %@: %@", directoryPath, error.localizedDescription)
        }
    }

    private func processWordRequest() {
        guard let directoryPath = directoryPathFromNewRequest(
            on: wordRequestPasteboard,
            type: SharedConstants.wordRequestPasteboardType,
            lastRequest: &lastWordRequest
        ) else {
            return
        }

        do {
            let documentURL = try BlankDocumentWriter.create(in: URL(fileURLWithPath: directoryPath, isDirectory: true))
            NSLog("Created blank Word document at %@", documentURL.path)
        } catch {
            NSLog("Failed to create blank Word document in %@: %@", directoryPath, error.localizedDescription)
        }
    }

    private func processPresentationRequest() {
        guard let directoryPath = directoryPathFromNewRequest(
            on: presentationRequestPasteboard,
            type: SharedConstants.presentationRequestPasteboardType,
            lastRequest: &lastPresentationRequest
        ) else {
            return
        }

        do {
            let presentationURL = try BlankPresentationWriter.create(in: URL(fileURLWithPath: directoryPath, isDirectory: true))
            NSLog("Created blank PowerPoint presentation at %@", presentationURL.path)
        } catch {
            NSLog("Failed to create blank PowerPoint presentation in %@: %@", directoryPath, error.localizedDescription)
        }
    }

    private func processFolderRequest() {
        guard let directoryPath = directoryPathFromNewRequest(
            on: folderRequestPasteboard,
            type: SharedConstants.folderRequestPasteboardType,
            lastRequest: &lastFolderRequest
        ) else {
            return
        }

        do {
            let folderURL = try createFolder(in: URL(fileURLWithPath: directoryPath, isDirectory: true))
            NSLog("Created folder at %@", folderURL.path)
        } catch {
            NSLog("Failed to create folder in %@: %@", directoryPath, error.localizedDescription)
        }
    }

    private func createFolder(in directory: URL) throws -> URL {
        let fileManager = FileManager.default
        var index = 1

        while true {
            let suffix = index == 1 ? "" : " \(index)"
            let folderURL = directory.appendingPathComponent("新建文件夹\(suffix)", isDirectory: true)
            if !fileManager.fileExists(atPath: folderURL.path) {
                try fileManager.createDirectory(at: folderURL, withIntermediateDirectories: false)
                return folderURL
            }
            index += 1
        }
    }

    private func directoryPathFromNewRequest(
        on pasteboard: NSPasteboard,
        type: String,
        lastRequest: inout String?
    ) -> String? {
        guard let request = pasteboard.string(forType: NSPasteboard.PasteboardType(type)), request != lastRequest else {
            return nil
        }
        lastRequest = request

        let requestParts = request.split(separator: "\n", maxSplits: 1, omittingEmptySubsequences: false)
        guard requestParts.count == 2 else {
            return nil
        }
        return String(requestParts[1])
    }

    func applicationSupportsSecureRestorableState(_ app: NSApplication) -> Bool {
        return true
    }
}
