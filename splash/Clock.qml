import QtQuick
import org.kde.kirigami as Kirigami

// The time, the date, and sixty ticks that fill with the seconds of this minute.
Rectangle {
    id: root
    property int stage
    readonly property int unit: Math.round(Math.min(width, height) / 9)
    readonly property bool motion: Kirigami.Units.longDuration > 1
    color: "#fafaf9"

    property date now: new Date()
    Timer { interval: 200; running: true; repeat: true; onTriggered: root.now = new Date() }
    Column {
        anchors.centerIn: parent
        spacing: Math.round(root.unit * 0.25)
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: Qt.formatTime(root.now, "HH:mm")
            color: "#161616"
            font.family: "IBM Plex Sans"
            font.pixelSize: Math.round(root.unit * 1.5)
        }
        Row {
            anchors.horizontalCenter: parent.horizontalCenter
            height: Math.round(root.unit * 0.2)
            spacing: Math.max(3, Math.round(root.unit * 0.05))
            Repeater {
                model: 60
                Rectangle {
                    required property int index
                    readonly property int second: root.now.getSeconds()
                    anchors.bottom: parent.bottom
                    width: 2
                    height: parent.height * (index === second ? 1 : 0.5)
                    color: index <= second ? "#0f62fe" : "#c6c6c6"
                    Behavior on height { enabled: root.motion; NumberAnimation { duration: 500; easing.type: Easing.OutCubic } }
                    Behavior on color { enabled: root.motion; ColorAnimation { duration: 300 } }
                }
            }
        }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: root.now.toLocaleDateString(Qt.locale("en_GB"), "dddd d MMMM")
            color: "#525252"
            font.family: "IBM Plex Sans"
            font.pixelSize: Math.round(root.unit * 0.22)
        }
    }
}
