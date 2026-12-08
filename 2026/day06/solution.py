"""Advent of Code 2026 - Day 06."""

from collections import defaultdict, deque
from itertools import permutations

from utils import DIRS4, DIRS8, grid, lines, numbers  # noqa: F401

ANCHORS_REAL = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
ANCHORS_TOY = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
TARGET_REAL = 2026
TARGET_TOY = 7


class Solution:
    def parse(self, raw: str):
        return raw.splitlines()

    def _edge_map(self, data: list[str]) -> dict[int, set[int]]:
        graph: dict[int, set[int]] = defaultdict(set)
        for line in data:
            if not line.strip():
                continue
            source, neighbors = line.split("-", 1)
            a = int(source)
            for part in neighbors.split(","):
                b = int(part)
                graph[a].add(b)
                graph[b].add(a)
        return graph

    def _bfs_distances(self, graph: dict[int, set[int]], start: int) -> dict[int, int]:
        dist = {start: 0}
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in graph[node]:
                if nxt in dist:
                    continue
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
        return dist

    def _center_light(self, graph: dict[int, set[int]]) -> int:
        corners = [node for node in graph if len(graph[node]) == 2]
        corner_dists = [self._bfs_distances(graph, corner) for corner in corners]
        for node in graph:
            if len({d[node] for d in corner_dists}) == 1:
                return node
        raise ValueError("no center")

    def _valid_grid_edges(self, graph: dict[int, set[int]], pos: dict[int, tuple[int, int]]) -> bool:
        for u, neighbors in graph.items():
            ui, uj = pos[u]
            for v in neighbors:
                if v < u:
                    continue
                vi, vj = pos[v]
                if abs(ui - vi) + abs(uj - vj) != 1:
                    return False
        return True

    def _grid_from_corners(
        self, graph: dict[int, set[int]], corners: list[int], n: int
    ) -> dict[int, tuple[int, int]]:
        dists = {c: self._bfs_distances(graph, c) for c in corners}
        nm1 = n - 1
        for tl, tr, bl, br in permutations(corners):
            pos: dict[int, tuple[int, int]] = {}
            ok = True
            for v in graph:
                i = (dists[tl][v] + dists[tr][v] - nm1) // 2
                j = (dists[tl][v] + dists[bl][v] - nm1) // 2
                if not (0 <= i < n and 0 <= j < n):
                    ok = False
                    break
                pos[v] = (i, j)
            if ok and len(pos) == len(graph) and self._valid_grid_edges(graph, pos):
                return pos
        raise ValueError("no corner layout")

    @staticmethod
    def _orient(i: int, j: int, kind: int) -> tuple[int, int]:
        for _ in range(kind % 4):
            i, j = j, -i
        if kind >= 4:
            j = -j
        return i, j

    def _plane_coords(
        self,
        pos: dict[int, tuple[int, int]],
        anchors: dict[int, tuple[int, int]],
        target: int,
    ) -> str:
        for kind in range(8):
            rotated = {node: self._orient(i, j, kind) for node, (i, j) in pos.items()}
            i1, j1 = rotated[1]
            ax, ay = anchors[1]
            tx, ty = ax - i1, ay - j1

            def world(node: int) -> tuple[int, int]:
                i, j = rotated[node]
                return i + tx, j + ty

            if world(2) == anchors[2] and world(3) == anchors[3]:
                x, y = world(target)
                return f"{x},{y}"
        raise ValueError("no plane orientation matched anchors")

    '''
    Finding center light is akin to finding the light which is equadistant from the four corners
    A corner is one which has only two wires attached to it. There should be only 4 of those
    Given BFS implementation, for each light in grid, find distance from that to all 4
    The light which has same distance across 4 corners is the center 
    '''
    def part1(self, data):
        graph = self._edge_map(data)
        return self._center_light(graph)

    '''
    Corners (degree 2) and n = sqrt(|V|). Label corners as TL/TR/BL/BR, then
    i = (d_TL + d_TR - (n-1)) / 2 and j = (d_TL + d_BL - (n-1)) / 2 for each light.
    Eight rotate/flip maps plus translation; match anchors on lights 1, 2, 3.
    '''
    def part2(self, data):
        graph = self._edge_map(data)
        n = int(len(graph) ** 0.5)
        corners = [node for node in graph if len(graph[node]) == 2]
        pos = self._grid_from_corners(graph, corners, n)
        if TARGET_REAL in graph:
            return self._plane_coords(pos, ANCHORS_REAL, TARGET_REAL)
        return self._plane_coords(pos, ANCHORS_TOY, TARGET_TOY)


