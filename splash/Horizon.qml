import QtQuick
import org.kde.kirigami as Kirigami

// The sun (06:00 to 18:00) or the moon (18:00 to 06:00) climbs to where the hour puts it.
Rectangle {
    id: root
    property int stage
    readonly property int unit: Math.round(Math.min(width, height) / 9)
    readonly property bool motion: Kirigami.Units.longDuration > 1
    color: "#fafaf9"

    readonly property date now: new Date()
    readonly property real hour: now.getHours() + now.getMinutes() / 60
    readonly property bool day: hour >= 6 && hour < 18
    readonly property real target: ((hour + 18) % 12) / 12
    readonly property real r: unit * 2
    property real pos: motion ? 0 : target
    property real pulse: 0
    NumberAnimation on pos { running: root.motion; from: 0; to: root.target; duration: 1800; easing.type: Easing.OutCubic }
    NumberAnimation on pulse { running: root.motion; from: 0; to: 1; duration: 2000; loops: Animation.Infinite }
    Item {
        id: sky
        x: root.width / 2
        y: Math.round(root.height / 2 + root.unit * 0.7)
        Repeater {
            model: 37
            Rectangle {
                required property int index
                readonly property real t: index / 36
                readonly property bool past: t <= root.pos
                x: -root.r * Math.cos(Math.PI * t) - 2
                y: -root.r * Math.sin(Math.PI * t) - 2
                // A light runs along the whole arc.
                readonly property real glow: root.motion ? Math.max(0, 1 - Math.abs(root.pulse * 1.3 - 0.15 - t) * 8) : 0
                width: 4; height: 4; radius: 2
                scale: 1 + glow
                color: past || glow > 0 ? "#0f62fe" : "#c6c6c6"
                opacity: past ? 1 : glow > 0 ? 0.3 + 0.7 * glow : 1
            }
        }
        Rectangle { x: -root.unit * 2.6; width: root.unit * 5.2; height: 2; color: "#e0e0e0" }
        Rectangle {
            readonly property int size: Math.round(root.unit * 0.42)
            x: -root.r * Math.cos(Math.PI * root.pos) - size / 2
            y: -root.r * Math.sin(Math.PI * root.pos) - size / 2
            width: size; height: size; radius: size / 2
            color: root.day ? "#0f62fe" : root.color
            border.color: "#0f62fe"
            border.width: 3
        }
        Text {
            y: Math.round(root.unit * 0.3)
            x: -width / 2
            text: root.now.toLocaleDateString(Qt.locale("en_GB"), "dddd d MMMM")
            color: "#161616"
            font.family: "IBM Plex Sans"
            font.pixelSize: Math.round(root.unit * 0.26)
        }
    }
}
