import AppKit

class SettingsWindowController: NSWindowController {
    private var viewController: SettingsViewController!

    init() {
        let viewController = SettingsViewController()
        let window = NSWindow(contentViewController: viewController)
        window.title = "\(SharedConstants.appName) 设置"
        window.styleMask = [.titled, .closable, .miniaturizable]
        window.setContentSize(NSSize(width: 460, height: 420))
        window.center()
        self.viewController = viewController
        super.init(window: window)
    }

    required init?(coder: NSCoder) {
        fatalError("init(coder:) has not been implemented")
    }
}

class SettingsViewController: NSViewController {
    private var formatPopUp: NSPopUpButton!
    private var separatorPopUp: NSPopUpButton!
    private var quotePopUp: NSPopUpButton!
    private var notificationCheckbox: NSButton!
    private var historyCheckbox: NSButton!

    override func loadView() {
        let containerView = NSView()
        containerView.translatesAutoresizingMaskIntoConstraints = false
        let stack = NSStackView()
        stack.orientation = .vertical
        stack.spacing = 16
        stack.alignment = .leading
        stack.translatesAutoresizingMaskIntoConstraints = false
        containerView.addSubview(stack)

        formatPopUp = makePopUp(title: "默认路径格式", items: PathFormat.allCases.map { $0.displayName })
        separatorPopUp = makePopUp(title: "多选分隔符", items: MultiSelectSeparator.allCases.map { $0.displayName })
        quotePopUp = makePopUp(title: "引号模式", items: QuoteMode.allCases.map { $0.displayName })
        notificationCheckbox = makeCheckbox(title: "复制后显示通知", action: #selector(notificationToggled))
        historyCheckbox = makeCheckbox(title: "启用历史记录", action: #selector(historyToggled))

        stack.addArrangedSubview(formatPopUp)
        stack.addArrangedSubview(separatorPopUp)
        stack.addArrangedSubview(quotePopUp)
        stack.addArrangedSubview(notificationCheckbox)
        stack.addArrangedSubview(historyCheckbox)

        let hintLabel = NSTextField(labelWithString: "提示：在 Finder 中选中文件，右键 → 快速操作 → \(SharedConstants.appName)。首次使用请在系统设置中启用 Finder 扩展。")
        hintLabel.font = .systemFont(ofSize: 11, weight: .regular)
        hintLabel.textColor = .secondaryLabelColor
        hintLabel.lineBreakMode = .byWordWrapping
        hintLabel.preferredMaxLayoutWidth = 400
        stack.addArrangedSubview(hintLabel)

        let buttonStack = NSStackView()
        buttonStack.orientation = .horizontal
        buttonStack.spacing = 12

        let enableButton = NSButton(title: "启用 Finder 扩展...", target: self, action: #selector(openExtensionPrefs))
        enableButton.bezelStyle = .rounded
        buttonStack.addArrangedSubview(enableButton)

        let refreshButton = NSButton(title: "刷新扩展", target: self, action: #selector(refreshExtension))
        refreshButton.bezelStyle = .rounded
        buttonStack.addArrangedSubview(refreshButton)

        stack.addArrangedSubview(buttonStack)

        NSLayoutConstraint.activate([
            stack.topAnchor.constraint(equalTo: containerView.topAnchor, constant: 24),
            stack.leadingAnchor.constraint(equalTo: containerView.leadingAnchor, constant: 24),
            stack.trailingAnchor.constraint(equalTo: containerView.trailingAnchor, constant: -24),
            stack.bottomAnchor.constraint(lessThanOrEqualTo: containerView.bottomAnchor, constant: -24),
        ])

        view = containerView
        loadSettings()
    }

    private func makePopUp(title: String, items: [String]) -> NSPopUpButton {
        let container = NSStackView()
        container.orientation = .horizontal
        container.spacing = 8

        let label = NSTextField(labelWithString: title)
        label.font = .systemFont(ofSize: 13)
        label.alignment = .right
        label.setContentHuggingPriority(.defaultHigh, for: .horizontal)

        let popUp = NSPopUpButton()
        popUp.addItems(withTitles: items)
        popUp.target = self
        popUp.action = #selector(popUpChanged(_:))

        container.addArrangedSubview(label)
        container.addArrangedSubview(popUp)
        container.arrangedSubviews.first?.widthAnchor.constraint(equalToConstant: 100).isActive = true
        return popUp
    }

    private func makeCheckbox(title: String, action: Selector) -> NSButton {
        let checkbox = NSButton(checkboxWithTitle: title, target: self, action: action)
        return checkbox
    }

    private func loadSettings() {
        let settings = SharedConstants.readSettings()
        let formatRaw = settings[SharedConstants.SettingsKey.defaultFormat.rawValue] as? Int ?? PathFormat.posix.rawValue
        let sepRaw = settings[SharedConstants.SettingsKey.multiSelectSeparator.rawValue] as? Int ?? MultiSelectSeparator.newline.rawValue
        let quoteRaw = settings[SharedConstants.SettingsKey.quoteMode.rawValue] as? Int ?? QuoteMode.auto.rawValue
        let showNotif = settings[SharedConstants.SettingsKey.showNotification.rawValue] as? Bool ?? true
        let enableHist = settings[SharedConstants.SettingsKey.enableHistory.rawValue] as? Bool ?? false

        formatPopUp.selectItem(at: formatRaw)
        separatorPopUp.selectItem(at: sepRaw)
        quotePopUp.selectItem(at: quoteRaw)
        notificationCheckbox.state = showNotif ? .on : .off
        historyCheckbox.state = enableHist ? .on : .off
    }

    private func saveSettings() {
        var settings = SharedConstants.readSettings()
        settings[SharedConstants.SettingsKey.defaultFormat.rawValue] = formatPopUp.indexOfSelectedItem
        settings[SharedConstants.SettingsKey.multiSelectSeparator.rawValue] = separatorPopUp.indexOfSelectedItem
        settings[SharedConstants.SettingsKey.quoteMode.rawValue] = quotePopUp.indexOfSelectedItem
        settings[SharedConstants.SettingsKey.showNotification.rawValue] = notificationCheckbox.state == .on
        settings[SharedConstants.SettingsKey.enableHistory.rawValue] = historyCheckbox.state == .on
        SharedConstants.writeSettings(settings)
    }

    @objc private func popUpChanged(_ sender: NSPopUpButton) {
        saveSettings()
    }

    @objc private func notificationToggled() {
        saveSettings()
    }

    @objc private func historyToggled() {
        saveSettings()
    }

    @objc private func openExtensionPrefs() {
        if let url = URL(string: "x-apple.systempreferences:com.apple.ExtensionsPreferences") {
            NSWorkspace.shared.open(url)
        }
    }

    @objc private func refreshExtension() {
        let alert = NSAlert()
        alert.messageText = "请手动启用扩展"
        alert.informativeText = "1. 系统设置 → 扩展 → 添加的扩展\n2. 勾选「\(SharedConstants.appName)」\n3. 在 Finder 中重新右键即可看到菜单。"
        alert.alertStyle = .informational
        alert.addButton(withTitle: "知道了")
        alert.runModal()
    }
}
