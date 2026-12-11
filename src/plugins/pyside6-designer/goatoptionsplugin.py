#!/usr/bin/env python3
"""Qt Designer plugin of the GOAToptions actor, the editor of
GOAToptions.dat of the GOAT grid generator and SOoptions.dat of its shapeopt
program with the tooltips of the switches. Connect a run directory signal to
setRundir or set the runDir property, and a tab change to save_modified.
"""

from PySide6.QtGui import QIcon
from PySide6.QtDesigner import QDesignerCustomWidgetInterface

from GOAToptions import GOAToptions
from optimizationplugin import _logo_pixmap

DESCRIPTION = ('GOAT options editor of GOAToptions.dat and SOoptions.dat '
               'with switch tooltips.')


class GOAToptionsPlugin(QDesignerCustomWidgetInterface):

    def __init__(self, parent=None):
        super(GOAToptionsPlugin, self).__init__(parent)
        self.initialized = False

    def initialize(self, core):
        if self.initialized:
            return
        self.initialized = True

    def isInitialized(self):
        return self.initialized

    def createWidget(self, parent):
        return GOAToptions(parent)

    def name(self):
        return 'GOAToptions'

    def group(self):
        return 'SOLPS'

    def icon(self):
        return QIcon(_logo_pixmap)

    def toolTip(self):
        return DESCRIPTION

    def whatsThis(self):
        return DESCRIPTION

    def isContainer(self):
        return False

    def domXml(self):
        return (
            '<ui language="c++" displayname="GOAT options">\n'
            ' <widget class="GOAToptions" name="goatOptions">\n'
            '  <property name="toolTip">\n'
            f'   <string>{DESCRIPTION}</string>\n'
            '  </property>\n'
            '  <property name="fileName">\n'
            '   <string>GOAToptions.dat</string>\n'
            '  </property>\n'
            ' </widget>\n'
            '</ui>\n'
        )

    def includeFile(self):
        return 'GOAToptions'
