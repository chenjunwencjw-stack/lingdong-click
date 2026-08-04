import Foundation

enum SharedConstants {
    static let appName = "灵动点击"
    static let bundleIdentifier = "com.lingdongcopy"
    static let extensionBundleIdentifier = "com.lingdongcopy.finderext"
    static let workbookRequestPasteboardName = "com.lingdongclick.workbook-request"
    static let workbookRequestPasteboardType = "com.lingdongclick.workbook-request.directory"
    static let wordRequestPasteboardName = "com.lingdongclick.word-request"
    static let wordRequestPasteboardType = "com.lingdongclick.word-request.directory"
    static let presentationRequestPasteboardName = "com.lingdongclick.presentation-request"
    static let presentationRequestPasteboardType = "com.lingdongclick.presentation-request.directory"
    static let folderRequestPasteboardName = "com.lingdongclick.folder-request"
    static let folderRequestPasteboardType = "com.lingdongclick.folder-request.directory"
    enum SettingsKey: String {
        case defaultFormat = "defaultFormat"
        case multiSelectSeparator = "multiSelectSeparator"
        case quoteMode = "quoteMode"
        case showNotification = "showNotification"
        case enableHistory = "enableHistory"
        case historyRecords = "historyRecords"
    }

    static var sharedSettingsURL: URL {
        let dir = FileManager.default.homeDirectoryForCurrentUser
            .appendingPathComponent("Library/Preferences", isDirectory: true)
        return dir.appendingPathComponent("com.lingdongcopy.settings.plist")
    }

    static func readSettings() -> [String: Any] {
        let url = sharedSettingsURL
        guard FileManager.default.fileExists(atPath: url.path),
              let data = try? Data(contentsOf: url),
              let plist = try? PropertyListSerialization.propertyList(from: data, format: nil) as? [String: Any] else {
            return [:]
        }
        return plist
    }

    static func writeSettings(_ settings: [String: Any]) {
        let url = sharedSettingsURL
        let parent = url.deletingLastPathComponent()
        try? FileManager.default.createDirectory(at: parent, withIntermediateDirectories: true, attributes: nil)
        if let data = try? PropertyListSerialization.data(fromPropertyList: settings, format: .binary, options: 0) {
            try? data.write(to: url, options: .atomic)
        }
    }
}

enum PathFormat: Int, CaseIterable {
    case posix = 0
    case hfs = 1
    case fileURL = 2
    case tilde = 3
    case filename = 4
    case parentDir = 5

    var displayName: String {
        switch self {
        case .posix: return "POSIX 路径"
        case .hfs: return "HFS 路径"
        case .fileURL: return "file:// URL"
        case .tilde: return "带 ~ 的路径"
        case .filename: return "仅文件名"
        case .parentDir: return "父目录路径"
        }
    }
}

enum MultiSelectSeparator: Int, CaseIterable {
    case newline = 0
    case space = 1
    case comma = 2
    case tab = 3

    var displayName: String {
        switch self {
        case .newline: return "换行"
        case .space: return "空格"
        case .comma: return "逗号"
        case .tab: return "Tab"
        }
    }

    var separator: String {
        switch self {
        case .newline: return "\n"
        case .space: return " "
        case .comma: return ","
        case .tab: return "\t"
        }
    }
}

enum QuoteMode: Int, CaseIterable {
    case auto = 0
    case always = 1
    case never = 2

    var displayName: String {
        switch self {
        case .auto: return "自动（含空格才加）"
        case .always: return "总是加引号"
        case .never: return "从不加引号"
        }
    }
}
