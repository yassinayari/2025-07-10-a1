import datetime

import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model

    def handleCreaGrafo(self, e):
        self._model.buildGraph(self._ddCategoryValue, self._view._dp1.value, self._view._dp2.value)
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Grafo correttamente creato."))
        n, a = self._model.getGraphDetails()
        self._view.txt_result.controls.append(ft.Text(f"Numero di nodi: {n}."))
        self._view.txt_result.controls.append(ft.Text(f"Numero di archi: {a}."))
        self._view.txt_result.controls.append(ft.Text("Date selezionate:"))
        self._view.txt_result.controls.append(ft.Text(f"Start date: {self._view._dp1.value.date()}"))
        self._view.txt_result.controls.append(ft.Text(f"End date: {self._view._dp2.value.date()}"))
        self._view.update_page()

    def handleBestProdotti(self,e):
        bestprodotti = self._model.getBestProdotti()
        self._view.txt_result.controls.append(ft.Text(f"I cinque prodotti più venduti sono:"))
        for p in bestprodotti:
            self._view.txt_result.controls.append(ft.Text(f"{p[0].product_name} with score {p[1]}"))
        self._view.update_page()


    def handleCercaCammino(self, e):
        pass

    def fillDDCategories(self):
        categories = self._model.getCategories()
        for category in categories:
            self._view._ddcategory.options.append(ft.dropdown.Option(key=category.category_name,
                                                                  data=category,
                                                                  on_click=self._choiceCategory))
            self._view.update_page()

    def _choiceCategory(self, e):
        self._ddCategoryValue = e.control.data

    def setDates(self):
        first, last = self._model.getDateRange()

        self._view._dp1.first_date = datetime.date(first.year, first.month, first.day)
        self._view._dp1.last_date = datetime.date(last.year, last.month, last.day)
        self._view._dp1.current_date = datetime.date(first.year, first.month, first.day)

        self._view._dp2.first_date = datetime.date(first.year, first.month, first.day)
        self._view._dp2.last_date = datetime.date(last.year, last.month, last.day)
        self._view._dp2.current_date = datetime.date(last.year, last.month, last.day)
