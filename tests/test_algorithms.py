import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from algorithms import bfs, dfs
from graph import Graph, load_graph
from main import resolve_location


class TestRouteFinder(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g, _ = load_graph()

    def test_graph_has_at_least_15_nodes(self):
        self.assertGreaterEqual(len(self.g.nodes()), 15)

    def test_edges_are_two_way(self):
        for a in self.g.nodes():
            for b in self.g.neighbors(a):
                self.assertTrue(self.g.has_edge(b, a))

    def test_bfs_route_is_valid(self):
        route, _ = bfs(self.g, "Municipal Hall", "UEP Library")
        self.assertEqual(route[0], "Municipal Hall")
        self.assertEqual(route[-1], "UEP Library")
        self.assertTrue(self.g.is_valid_route(route))

    def test_dfs_route_is_valid(self):
        route, _ = dfs(self.g, "Municipal Hall", "UEP Library")
        self.assertEqual(route[0], "Municipal Hall")
        self.assertEqual(route[-1], "UEP Library")
        self.assertTrue(self.g.is_valid_route(route))

    def test_bfs_is_never_longer_than_dfs(self):
        for a in self.g.nodes():
            for b in self.g.nodes():
                r1, _ = bfs(self.g, a, b)
                r2, _ = dfs(self.g, a, b)
                self.assertEqual(r1 is None, r2 is None)
                if r1:
                    self.assertLessEqual(len(r1), len(r2))
                    self.assertTrue(self.g.is_valid_route(r1))
                    self.assertTrue(self.g.is_valid_route(r2))

    def test_bfs_finds_fewest_edges(self):
        g = Graph()
        for a, b in [("A", "B"), ("B", "C"), ("C", "D"), ("A", "D")]:
            g.add_edge(a, b)
        self.assertEqual(bfs(g, "A", "D")[0], ["A", "D"])

    def test_no_route_between_disconnected_areas(self):
        self.assertIsNone(bfs(self.g, "Municipal Hall", "Barangay Hall East")[0])
        self.assertIsNone(dfs(self.g, "Municipal Hall", "Barangay Hall East")[0])

    def test_same_start_and_goal(self):
        self.assertEqual(bfs(self.g, "Pier", "Pier")[0], ["Pier"])
        self.assertEqual(dfs(self.g, "Pier", "Pier")[0], ["Pier"])

    def test_isolated_pair_can_reach_each_other(self):
        self.assertIsNotNone(bfs(self.g, "Barangay Hall East", "Barangay Chapel East")[0])

    def test_unknown_location_rejected(self):
        self.assertIsNone(resolve_location("Atlantis", self.g))

    def test_name_is_case_insensitive_and_number_works(self):
        self.assertEqual(resolve_location("  pier ", self.g), "Pier")
        self.assertEqual(resolve_location("1", self.g), self.g.nodes()[0])


if __name__ == "__main__":
    unittest.main()
