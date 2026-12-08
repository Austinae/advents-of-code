"""Advent of Code 2026 - Day 06."""

from collections import defaultdict, deque

from utils import DIRS4, DIRS8, grid, lines, numbers  # noqa: F401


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

    def part1(self, data):
        graph = self._edge_map(data)
        corners = [node for node in graph if len(graph[node]) == 2]
        corner_dists = [self._bfs_distances(graph, corner) for corner in corners]
        for node in graph:
            lengths = {d[node] for d in corner_dists}
            if len(lengths) == 1:
                return node

    def part2(self, data):
        raise NotImplementedError


'''
Finding center light is akin to finding the light which is equadistant from the four corners
A corner is one which has only two wires attached to it. There should be only 4 of those
Given BFS implementation, for each light in grid, find distance from that to all 4
The light which has same distance across 4 corners is the center 
'''