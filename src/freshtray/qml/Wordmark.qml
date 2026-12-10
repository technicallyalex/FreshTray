import QtQuick
import QtQuick.Window

Item {
    id: logo
    property bool onDarkSurface: Theme.dark
    property real markHeight: 22
    implicitHeight: markHeight
    implicitWidth: markHeight * 619 / 128
    Accessible.role: Accessible.Graphic
    Accessible.name: "FreshTray"

    Image {
        anchors.fill: parent
        source: Qt.resolvedUrl(logo.onDarkSurface
            ? "../../assets/brand/freshtray-logo-dark.svg"
            : "../../assets/brand/freshtray-logo.svg")
        sourceSize: Qt.size(Math.ceil(logo.implicitWidth * Screen.devicePixelRatio),
                            Math.ceil(logo.implicitHeight * Screen.devicePixelRatio))
        fillMode: Image.PreserveAspectFit
    }
}
