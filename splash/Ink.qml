import QtQuick
import org.kde.kirigami as Kirigami

// The greeting fills with ink. An estimate from the time passed: fast first, then slower, never quite full.
Rectangle {
    id: root
    property int stage
    readonly property int unit: Math.round(Math.min(width, height) / 9)
    readonly property bool motion: Kirigami.Units.longDuration > 1
    color: "#fafaf9"

    readonly property int hour: new Date().getHours()
    property real t: motion ? 0 : 60
    readonly property real fill: 1 - Math.exp(-t / 5)
    NumberAnimation on t { running: root.motion; from: 0; to: 60; duration: 60000 }
    Text {
        id: pale
        anchors.centerIn: parent
        text: root.hour < 5 ? "Good night" : root.hour < 12 ? "Good morning" : root.hour < 18 ? "Good afternoon" : "Good evening"
        color: "#d4d4d2"
        font.family: "IBM Plex Sans"
        font.pixelSize: Math.round(root.unit * 0.9)
        Item {
            width: parent.width * root.fill
            height: parent.height
            clip: true
            Text { text: pale.text; font: pale.font; color: "#161616" }
        }
        Rectangle {
            x: parent.width * root.fill
            y: parent.height * 0.12
            width: 3
            height: parent.height * 0.76
            color: "#0f62fe"
            SequentialAnimation on opacity {
                running: root.motion
                loops: Animation.Infinite
                NumberAnimation { to: 0.25; duration: 600; easing.type: Easing.InOutSine }
                NumberAnimation { to: 1; duration: 600; easing.type: Easing.InOutSine }
            }
        }
    }
}
