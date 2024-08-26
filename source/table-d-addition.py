#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Apprentissage des tables de multiplication.
__author__ = "Cyrille BIOT <cyrille@cbiot.fr>"
__copyright__ = "Copyleft"
__credits__ = "Cyrille BIOT <cyrille@cbiot.fr>"
__license__ = "GPL"
__version__ = "2.0"
__date__ = "2024/08/26"
__maintainer__ = "Cyrille BIOT <cyrille@cbiot.fr>"
__email__ = "cyrille@cbiot.fr"
__status__ = "Devel"
"""

import os
import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, GdkPixbuf, Gdk, GLib

class Addition(Gtk.Window):

    def __init__(self):

        # Quelques variables pour l'environnement
        if os.path.exists('.git'):
            # On est dans le git
            self.dirBase = './source/'
        else:
            if os.path.isdir('/usr/share/table-d-addition/') == True:
                # Sur install paquet
                self.dirBase = '/usr/share/table-d-addition/'
            else:
                # en dev
                self.dirBase = './'
        print("SELF DIR : ", self.dirBase)

        # Creation de l'application
        super().__init__(title="Table addition")
        self.set_icon_from_file(self.dirBase + "apropos.png")
        self.set_resizable(True)

        # Le grid pour les entetes
        grid0 = Gtk.Grid()
        grid0.set_column_homogeneous(True)
        grid0.set_row_homogeneous(True)
        self.add(grid0)

        # Le grid de la table de Pythagore
        grid = Gtk.Grid()
        grid.set_column_homogeneous(True)
        grid.set_row_homogeneous(True)
        self.add(grid)

        # Les variables (globales)
        self.button = [0] * 100
        self.somme = [0] * 100
        self.terme2 = [0] * 100
        self.terme1  = [0] * 100

        b = 0
        i = 1

        while i <= 10:
            j = 1
            while j <= 10:
                self.button[b] = Gtk.Button(label=i + j)
                self.terme2[b] = i
                self.terme1[b] = j
                self.somme[b] = str(i + j)
                grid.attach(self.button[b], i, j, 1, 1)
                self.button[b].connect("clicked", self.clic_produit, self.button[b], b)
                self.button[b].set_name('case')
                j += 1
                b += 1
            i += 1

        # Toogle button Aff/masquer
        self.buttonAffMasquer = Gtk.ToggleButton(label="Afficher/Masquer")
        self.buttonAffMasquer.set_active(True)
        self.buttonAffMasquer.connect("toggled", self.clic_aff_masquer)
        grid.attach(self.buttonAffMasquer, 0, 11, 3, 1)

        self.entryX = Gtk.Entry()
        self.entryX.set_text(". + . = .")
        self.entryX.set_alignment(0.5)
        grid.attach(self.entryX,4, 11, 5, 1)

        # A propos
        buttonAbout = Gtk.Button(label="?")
        buttonAbout.connect("clicked", self.on_about)
        grid.attach(buttonAbout, 10, 11, 1, 1)

        # Entete horizontale
        buttonEX = Gtk.Button(label="+")
        grid.attach(buttonEX, 0, 0, 1, 1)
        buttonEX.set_name('entete')

        buttonE1 = Gtk.Button(label="1")
        grid.attach(buttonE1, 1, 0, 1, 1)
        buttonE1.set_name('entete')

        buttonE2 = Gtk.Button(label="2")
        grid.attach(buttonE2, 2, 0, 1, 1)
        buttonE2.set_name('entete')

        buttonE3 = Gtk.Button(label="3")
        grid.attach(buttonE3, 3, 0, 1, 1)
        buttonE3.set_name('entete')

        buttonE4 = Gtk.Button(label="4")
        grid.attach(buttonE4, 4, 0, 1, 1)
        buttonE4.set_name('entete')

        buttonE5 = Gtk.Button(label="5")
        grid.attach(buttonE5, 5, 0, 1, 1)
        buttonE5.set_name('entete')

        buttonE6 = Gtk.Button(label="6")
        grid.attach(buttonE6, 6, 0, 1, 1)
        buttonE6.set_name('entete')

        buttonE7 = Gtk.Button(label="7")
        grid.attach(buttonE7, 7, 0, 1, 1)
        buttonE7.set_name('entete')

        buttonE8 = Gtk.Button(label="8")
        grid.attach(buttonE8, 8, 0, 1, 1)
        buttonE8.set_name('entete')

        buttonE9 = Gtk.Button(label="9")
        grid.attach(buttonE9, 9, 0, 1, 1)
        buttonE9.set_name('entete')

        buttonE10 = Gtk.Button(label="10")
        grid.attach(buttonE10, 10, 0, 1, 1)
        buttonE10.set_name('entete')

        # Entete verticale
        buttonEV1 = Gtk.Button(label="1")
        grid.attach(buttonEV1, 0, 1, 1, 1)
        buttonEV1.set_name('entete')

        buttonEV2 = Gtk.Button(label="2")
        grid.attach(buttonEV2, 0, 2, 1, 1)
        buttonEV2.set_name('entete')

        buttonEV3 = Gtk.Button(label="3")
        grid.attach(buttonEV3, 0, 3, 1, 1)
        buttonEV3.set_name('entete')

        buttonEV4 = Gtk.Button(label="4")
        grid.attach(buttonEV4, 0, 4, 1, 1)
        buttonEV4.set_name('entete')

        buttonEV5 = Gtk.Button(label="5")
        grid.attach(buttonEV5, 0, 5, 1, 1)
        buttonEV5.set_name('entete')

        buttonEV6 = Gtk.Button(label="6")
        grid.attach(buttonEV6, 0, 6, 1, 1)
        buttonEV6.set_name('entete')

        buttonEV7 = Gtk.Button(label="7")
        grid.attach(buttonEV7, 0, 7, 1, 1)
        buttonEV7.set_name('entete')

        buttonEV8 = Gtk.Button(label="8")
        grid.attach(buttonEV8, 0, 8, 1, 1)
        buttonEV8.set_name('entete')

        buttonEV9 = Gtk.Button(label="9")
        grid.attach(buttonEV9, 0, 9, 1, 1)
        buttonEV9.set_name('entete')

        buttonEV10 = Gtk.Button(label="10")
        grid.attach(buttonEV10, 0, 10, 1, 1)
        buttonEV10.set_name('entete')

        # On fixe les 2 grids
        grid0.attach(grid, 1, 1, 1, 1)


    def clic_aff_masquer(self, button):
        k = 0
        while k <= 99:
            if button.get_active():
                state = "on"
                self.button[k].set_name('case')
                self.button[k].set_label(self.somme[k])


            else:
                self.button[k].set_name('caseMasquee')
                self.button[k].set_label('')
                state = "off"
            k += 1

        print("Button was turned", state)

    def clic_produit(self, widget, button, b):
        """
        Fonction permettant l'affichage de l'entree
        Terme 1 + Terme 2 = Produit
        :param widget:
        :return:
        """
        # On initialise le CSS de tous les boutons du grid0 à chaque clic
        k = 0
        while k <= 99:

            if self.buttonAffMasquer.get_active():
                self.button[k].set_name('case')

            else:
                self.button[k].set_name('caseMasquee')
                self.button[k].set_label('')

            k += 1


        # debug
        print("Somme : ", self.somme[b])
        print("Terme 1 : ", self.terme1[b])
        print("Terme 2 : ", self.terme2[b])
        print("-"*20)

        # Bouton cliqué en rouge
        self.button[b].set_label(self.somme[b])
        self.button[b].set_name('caseActive')

        # Mise à jour de l'entry
        self.entryX.set_text(str(self.terme1[b]) + " + " + str(self.terme2[b]) + " = " + str(self.somme[b]))

    def gtk_style(self):
        """
        Fonction de gestion des styles CSS
        :param widget:
        :return:
        """
        style_provider = Gtk.CssProvider()
        style_provider.load_from_path(self.dirBase + 'Xstyle.css')

        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(),
            style_provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )
    def on_about(self, widget):
        """
        Fonction de la Boite de Dialogue About
        :param widget:
        :return:
        """
        # Recuperation n° de version
        print(__doc__)
        lignes = __doc__.split("\n")
        for l in lignes:
            if '__version__' in l:
                version = l[15:-1]
            if '__date__' in l:
                dateGtKBox = l[12:-1]

        authors = ["Cyrille BIOT"]
        documenters = ["Cyrille BIOT"]
        self.dialog = Gtk.AboutDialog()
        logo = GdkPixbuf.Pixbuf.new_from_file(self.dirBase + "apropos.png")
        if logo != None:
            self.dialog.set_logo(logo)
        else:
            print("A GdkPixbuf Error has occurred.")
        self.dialog.set_name("Gtk.AboutDialog")
        self.dialog.set_version(version)
        self.dialog.set_copyright("(C) 2024 Cyrille BIOT")
        self.dialog.set_comments("Table de Pythagore\n\n" \
                                 "[" + dateGtKBox + "]")
        self.dialog.set_license("GNU General Public License (GPL), version 3.\n"
                                "This program is free software: you can redistribute it and/or modify\n"
                                "it under the terms of the GNU General Public License as published by\n"
                                "the Free Software Foundation, either version 3 of the License, or\n"
                                "(at your option) any later version.\n"
                                "\n"
                                "This program is distributed in the hope that it will be useful,\n"
                                "but WITHOUT ANY WARRANTY; without even the implied warranty of\n"
                                "MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the\n"
                                "GNU General Public License for more details.\n"
                                "You should have received a copy of the GNU General Public License\n"
                                "along with this program.  If not, see <https://www.gnu.org/licenses/>\n")
        self.dialog.set_website("https://cbiot.fr")
        self.dialog.set_website_label("cbiot.fr")
        self.dialog.set_website("https://framagit.org/CyrilleBiot/table-de-pythagore")
        self.dialog.set_website_label("GIT ")
        self.dialog.set_authors(authors)
        self.dialog.set_documenters(documenters)
        self.dialog.set_translator_credits("Cyrille BIOT")
        self.dialog.connect("response", self.on_about_reponse)
        self.dialog.run()

    def on_about_reponse(self, dialog, response):
        """
        Fonction fermant la boite de dialogue About
        :param widget:
        :param response:
        :return:
        """
        self.dialog.destroy()


win = Addition()
win.gtk_style()
win.connect("destroy", Gtk.main_quit)
win.show_all()

Gtk.main()