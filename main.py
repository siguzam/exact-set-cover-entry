import sys


def parse_instances(data):
    tokens = iter(map(int, data.split()))
    try:
        cases = next(tokens)
    except StopIteration:
        return []

    instances = []
    for _ in range(cases):
        universe_size = next(tokens)
        subset_count = next(tokens)
        masks = []
        for _ in range(subset_count):
            size = next(tokens)
            mask = 0
            for _ in range(size):
                element = next(tokens)
                if 1 <= element <= universe_size:
                    mask |= 1 << (element - 1)
            masks.append(mask)
        instances.append((universe_size, masks))
    return instances


def reduce_and_bound(universe_size, masks):
    full = (1 << universe_size) - 1
    masks = [mask & full for mask in masks if mask & full]
    uncovered = full
    chosen = 0

    while True:
        frequencies = [0] * universe_size
        owner = [-1] * universe_size
        for index, mask in enumerate(masks):
            bits = mask & uncovered
            while bits:
                bit = bits & -bits
                element = bit.bit_length() - 1
                frequencies[element] += 1
                owner[element] = index
                bits ^= bit
        essential = {owner[i] for i, count in enumerate(frequencies) if count == 1}
        essential.discard(-1)
        if not essential:
            break
        chosen += len(essential)
        for index in essential:
            uncovered &= ~masks[index]
        masks = [mask for i, mask in enumerate(masks) if i not in essential]
        if not uncovered:
            return chosen, [], chosen, uncovered

    masks = [mask & uncovered for mask in masks if mask & uncovered]
    masks.sort(key=lambda mask: (-mask.bit_count(), mask))
    kept = []
    for mask in masks:
        if any(mask | other == other for other in kept):
            continue
        kept = [other for other in kept if other | mask != mask]
        kept.append(mask)
    masks = kept

    if uncovered and not masks:
        return None, [], chosen, uncovered

    remaining = uncovered
    greedy = []
    while remaining:
        best = max(range(len(masks)), key=lambda i: ((masks[i] & remaining).bit_count(), -i))
        gain = masks[best] & remaining
        if not gain:
            return None, [], chosen, uncovered
        greedy.append(best)
        remaining &= ~masks[best]

    # Remove redundant choices, then try one-for-many replacements.
    changed = True
    while changed:
        changed = False
        for index in greedy[:]:
            covered = 0
            for other in greedy:
                if other != index:
                    covered |= masks[other]
            if covered == uncovered:
                greedy.remove(index)
                changed = True
                break
    covered = uncovered
    for index in greedy:
        covered &= ~masks[index]
    for index, mask in enumerate(masks):
        if index in greedy:
            continue
        gain = mask & uncovered
        if not gain:
            continue
        replacement = [i for i in greedy if masks[i] & gain]
        if replacement:
            new_covered = mask
            for i in greedy:
                if i not in replacement:
                    new_covered |= masks[i]
            if new_covered & uncovered == uncovered and len(greedy) - len(replacement) + 1 < len(greedy):
                greedy = [i for i in greedy if i not in replacement] + [index]
    return chosen + len(greedy), masks, chosen, uncovered


def solve(universe_size, input_masks):
    if universe_size == 0:
        return 0
    full = (1 << universe_size) - 1
    if any(mask & full == full for mask in input_masks):
        return 1
    result = reduce_and_bound(universe_size, input_masks)
    if result[0] is None:
        return -1
    best_total, masks, fixed, target = result
    if target == 0:
        return fixed
    best = best_total - fixed
    coverers = [[] for _ in range(universe_size)]
    for index, mask in enumerate(masks):
        bits = mask & target
        while bits:
            bit = bits & -bits
            coverers[bit.bit_length() - 1].append(index)
            bits ^= bit
    memo = {}

    def packing_bound(remaining):
        elements = []
        bits = remaining
        while bits:
            bit = bits & -bits
            element = bit.bit_length() - 1
            elements.append((len(coverers[element]), element))
            bits ^= bit
        used_sets = 0
        bound = 0
        for _, element in sorted(elements):
            choices = 0
            for index in coverers[element]:
                choices |= 1 << index
            if not choices & used_sets:
                used_sets |= choices
                bound += 1
        return bound

    def search(remaining, depth):
        nonlocal best
        if not remaining:
            if depth < best:
                best = depth
            return
        if depth + packing_bound(remaining) >= best:
            return
        if remaining.bit_count() <= 64:
            prior = memo.get(remaining)
            if prior is not None and prior <= depth:
                return
            memo[remaining] = depth
        bits = remaining
        selected = -1
        choices = None
        fewest = len(masks) + 1
        while bits:
            bit = bits & -bits
            element = bit.bit_length() - 1
            available = [i for i in coverers[element] if masks[i] & remaining]
            if len(available) < fewest:
                selected, choices, fewest = element, available, len(available)
                if fewest <= 1:
                    break
            bits ^= bit
        if not choices:
            return
        choices.sort(key=lambda i: -(masks[i] & remaining).bit_count())
        for index in choices:
            search(remaining & ~masks[index], depth + 1)

    search(target, 0)
    return fixed + best


def main():
    instances = parse_instances(sys.stdin.buffer.read())
    answers = [str(solve(universe_size, masks)) for universe_size, masks in instances]
    sys.stdout.write("\n".join(answers))
    if answers:
        sys.stdout.write("\n")


if __name__ == "__main__":
    main()
