"""Finite checks for the graph family and path in Theorem 1."""

from functools import lru_cache
from itertools import combinations, permutations, product
from math import factorial

BITS = (0, 1)
LABELS = tuple(product(BITS, repeat=2))


def gamma(left, right):
    index, bit_a, bit_b = left
    other, bit_c, bit_d = right
    return bool(index != other and (bit_a or bit_d) and (bit_c or bit_b))


def path(left, right):
    return bool(left[0] != right[0] and (left[1] or right[1]))


def mixer(vertex, path_vertex):
    index, bit_a, bit_b = vertex
    side, label = path_vertex
    return ((index, label, bit_b), (side, bit_a)) if side else (
        (index, bit_a, label), (side, bit_b))


def reachable(vertices, adjacency):
    reached = {vertices[0]}
    stack = [vertices[0]]
    while stack:
        neighbors = {vertex for vertex in vertices if adjacency(stack[-1], vertex)}
        stack.pop()
        stack.extend(neighbors - reached)
        reached.update(neighbors)
    return len(reached)


def verify_path_factors():
    matrices = tuple(
        ((top, middle), (middle, bottom))
        for top, middle, bottom in product(BITS, repeat=3)
    )
    matches = 0
    for cofactor, factor in product(matrices, repeat=2):
        for relabel in permutations(LABELS):
            if all(path(left, right) == bool(cofactor[image[0]][other[0]]
                                             and factor[image[1]][other[1]])
                   for (left, image), (right, other) in product(zip(LABELS, relabel), repeat=2)):
                assert not all(factor[bit][bit] for bit in BITS)
                matches += 1
                break
    assert matches > 0
    assert reachable(LABELS, path) == 4
    assert len({tuple(path(left, right) for right in LABELS) for left in LABELS}) == 4
    print(f"P4: {matches} of 64 ordered labelled two-vertex factor pairs match; "
          "each matching second factor has a loopless vertex.")


def verify_family(size):
    vertices = tuple((index, *bits) for index, bits in product(range(size), LABELS))
    matrix = tuple(tuple(gamma(left, right) for right in vertices) for left in vertices)
    count = len(vertices)
    index_of = {vertex: index for index, vertex in enumerate(vertices)}
    assert reachable(vertices, gamma) == count
    assert all(gamma(left, right) for left, right in combinations([(i, 1, 1) for i in range(3)], 2))
    masks = tuple(sum(1 << index for index, adjacent in enumerate(row) if adjacent) for row in matrix)
    assert len(set(masks)) == count
    for (i, (block, bit_a, bit_b)), (j, (other, bit_c, bit_d)) in product(enumerate(vertices), repeat=2):
        assert (masks[i] & ~masks[j] == 0) == (block == other and bit_a <= bit_c and bit_b <= bit_d)

    @lru_cache(maxsize=None)
    def independent_number(mask):
        if not mask:
            return 0
        vertex = (mask & -mask).bit_length() - 1
        rest = mask ^ (1 << vertex)
        return max(independent_number(rest), 1 + independent_number(rest & ~masks[vertex]))

    assert independent_number((1 << count) - 1) == size + 2
    assert 2 * size > size + 2
    independent_number.cache_clear()

    columns = {tuple(row[column] for row in matrix): column for column in range(count)}
    assert len(columns) == count
    compatible = 0
    for blocks, swaps in product(permutations(range(size)), product(BITS, repeat=size)):
        left_perm = tuple(index_of[(blocks[index], bit_b, bit_a) if swaps[index]
                                   else (blocks[index], bit_a, bit_b)]
                          for index, bit_a, bit_b in vertices)
        inverse = sorted(range(count), key=left_perm.__getitem__)
        right_perm = tuple(columns.get(tuple(matrix[row][column] for row in inverse))
                           for column in range(count))
        if None not in right_perm:
            assert right_perm == left_perm
            compatible += 1
    assert compatible == 2 * factorial(size)

    domain = tuple(product(vertices, LABELS))
    images = {point: mixer(*point) for point in domain}
    assert set(images.values()) == set(domain)
    assert all(images[image] == point for point, image in images.items())
    assert images[(vertices[0], (0, 0))][0] != images[(vertices[0], (0, 1))][0]
    for (graph_a, path_a), (graph_b, path_b) in product(domain, repeat=2):
        image_a, side_a = images[(graph_a, path_a)]
        image_b, side_b = images[(graph_b, path_b)]
        assert (gamma(graph_a, graph_b) and path(path_a, path_b)) == (
            gamma(image_a, image_b) and path(side_a, side_b))
    print(f"m={size}: independence number {size + 2}; {compatible} diagonal pairs among "
          f"{factorial(size) * 2 ** size} left candidates; {len(domain) ** 2} mixer adjacency pairs.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled (python3 verify.py).")
    verify_path_factors()
    for size in (3, 4, 5):
        verify_family(size)
