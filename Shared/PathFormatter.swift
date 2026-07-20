import Foundation

struct PathFormatter {
    static func format(url: URL, as pathFormat: PathFormat) -> String {
        switch pathFormat {
        case .posix:
            return url.path

        case .hfs:
            return hfsPath(from: url)

        case .fileURL:
            return url.absoluteString

        case .tilde:
            return tildePath(from: url)

        case .filename:
            return url.lastPathComponent

        case .parentDir:
            return url.deletingLastPathComponent().path
        }
    }

    static func formatMultiple(urls: [URL], format: PathFormat, separator: String, quoteMode: QuoteMode) -> String {
        let paths = urls.map { PathFormatter.format(url: $0, as: format) }
        let joined = paths.joined(separator: separator)
        return applyQuotes(joined, mode: quoteMode, separator: separator)
    }

    private static func applyQuotes(_ path: String, mode: QuoteMode, separator: String) -> String {
        switch mode {
        case .never:
            return path
        case .always:
            if separator == "\n" || separator == "\t" {
                let parts = path.components(separatedBy: separator)
                return parts.map { "\"\($0)\"" }.joined(separator: separator)
            }
            return "\"\(path)\""
        case .auto:
            if path.contains(" ") {
                if separator == "\n" || separator == "\t" {
                    let parts = path.components(separatedBy: separator)
                    return parts.map { part in
                        part.contains(" ") ? "\"\(part)\"" : part
                    }.joined(separator: separator)
                }
                return "\"\(path)\""
            }
            return path
        }
    }

    private static func hfsPath(from url: URL) -> String {
        let path = url.path
        let volume = volumeName(from: url)
        let trimmed = path.hasPrefix("/") ? String(path.dropFirst()) : path
        let components = trimmed.split(separator: "/", omittingEmptySubsequences: true)
        let hfsComponents = [volume] + components.map { String($0) }
        return hfsComponents.joined(separator: ":")
    }

    private static func volumeName(from url: URL) -> String {
        let homeDir = FileManager.default.homeDirectoryForCurrentUser
        if url.path.hasPrefix(homeDir.path) {
            return "Macintosh HD"
        }
        var url = url
        while url.path != "/" {
            let parent = url.deletingLastPathComponent()
            if parent.path == "/" {
                return url.lastPathComponent
            }
            url = parent
        }
        return "Macintosh HD"
    }

    private static func tildePath(from url: URL) -> String {
        let homeDir = FileManager.default.homeDirectoryForCurrentUser
        let homePath = homeDir.path
        let path = url.path
        if path.hasPrefix(homePath) {
            return "~" + String(path.dropFirst(homePath.count))
        }
        return path
    }
}
