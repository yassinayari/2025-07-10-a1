import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._allNodes = []
        self._grafo = nx.DiGraph()
        self._idMapProducts = {}

    def getDateRange(self):
        return DAO.getDateRange()

    def getCategories(self):
        return DAO.getAllCategories()

    def buildGraph(self, cat, date1, date2):
        self._allNodes = DAO.getAllProductsofCategories(cat)
        self._grafo.add_nodes_from(self._allNodes)
        for product in self._allNodes:
            self._idMapProducts[product.product_id] = product
        allEdges = DAO.getEdges(cat, date1, date2, self._idMapProducts)
        for e in allEdges:
            self._grafo.add_edge(e[0], e[1], weight=e[2])

    def getBestProdotti(self):
        bestprodotti = []
        for n in self._grafo.nodes:
            score = 0
            for e_out in self._grafo.out_edges(n, data=True):
                score += e_out[2]["weight"]
            for e_in in self._grafo.in_edges(n, data=True):
                score -= e_in[2]["weight"]

            bestprodotti.append((n, score))

        bestprodotti.sort(reverse=True, key=lambda x: x[1])
        return bestprodotti[0:5]

    def getGraphDetails(self):
        return self._grafo.number_of_nodes(), self._grafo.number_of_edges()



