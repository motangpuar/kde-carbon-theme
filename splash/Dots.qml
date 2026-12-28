import QtQuick
import org.kde.kirigami as Kirigami

// A field of dots; a ring runs outward from the centre.
Rectangle {
    id: root
    property int stage
    readonly property int unit: Math.round(Math.min(width, height) / 9)
    readonly property bool motion: Kirigami.Units.longDuration > 1
    color: "#fafaf9"

    property real phase: 0
    NumberAnimation on phase { running: root.motion; from: 0; to: 1; duration: 2200; loops: Animation.Infinite }
    Grid {
        anchors.centerIn: parent
        columns: 17
        spacing: Math.round(root.unit * 0.3)
        Repeater {
            model: 17 * 9
            Item {
                id: cell
                required property int index
                readonly property real d: Math.hypot(index % 17 - 8, Math.floor(index / 17) - 4) / 9
                readonly property real glow: root.motion ? Math.max(0, 1 - Math.abs(root.phase * 1.5 - 0.2 - d) * 4.5) : (d === 0 ? 1 : 0)
                width: 4; height: 4
                Rectangle { anchors.centerIn: parent; width: 4; height: 4; radius: 2; color: "#c6c6c6" }
                Rectangle { anchors.centerIn: parent; width: 4 + 8 * cell.glow; height: width; radius: width / 2; color: "#0f62fe"; opacity: cell.glow }
            }
        }
    }
}
