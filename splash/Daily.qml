import QtQuick

// A different splash each day.
Rectangle {
    property int stage
    color: "#fafaf9"
    Loader {
        anchors.fill: parent
        readonly property var names: ["Line", "Dots", "Clock", "Horizon", "Ink"]
        source: names[Math.floor((Date.now() / 60000 - new Date().getTimezoneOffset()) / 1440) % names.length] + ".qml"
    }
}
