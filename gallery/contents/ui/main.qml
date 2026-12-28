// Test sheet for preview.sh: every Plasma control the theme draws. Not installed.
import QtQuick
import QtQuick.Layouts
import org.kde.kirigami as Kirigami
import org.kde.plasma.plasmoid
import org.kde.plasma.components as PC
import org.kde.plasma.extras as PE

PlasmoidItem {
    preferredRepresentation: fullRepresentation
    fullRepresentation: Rectangle {
        Kirigami.Theme.inherit: false
        Kirigami.Theme.colorSet: Kirigami.Theme.Complementary
        color: Kirigami.Theme.backgroundColor
        GridLayout {
            anchors { left: parent.left; top: parent.top; margins: 40 }
            columns: 4; columnSpacing: 40; rowSpacing: 24
            PC.Button { text: "Button"; icon.name: "document-save" }
            PC.Button { text: "Pressed"; down: true }
            PC.Button { text: "Disabled"; enabled: false }
            PC.ToolButton { text: "Checked tool"; checkable: true; checked: true }
            PC.Switch { text: "Off" }
            PC.Switch { text: "On"; checked: true }
            PC.CheckBox { text: "Off" }
            PC.CheckBox { text: "On"; checked: true }
            PC.RadioButton { text: "Off" }
            PC.RadioButton { text: "On"; checked: true }
            PC.Slider { value: 0.4 }
            PC.ProgressBar { value: 0.6 }
            PE.PasswordField { placeholderText: "Password"; focus: true; Component.onCompleted: forceActiveFocus() }
            PC.TextField { text: "Text field" }
            PC.ComboBox { model: ["Combo box"] }
            PC.SpinBox { value: 12 }
            PC.TabBar { Layout.columnSpan: 2; PC.TabButton { text: "First tab" } PC.TabButton { text: "Second tab" } }
            PC.BusyIndicator {}
            PC.Label { text: "Label text" }
        }
    }
}
