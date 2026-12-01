#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>

namespace {
constexpr int max_n = 16;
using Bits = std::uint32_t;
using EdgeMask = std::array<std::uint64_t, 4>;

struct Enumerator {
    int n;
    int end;
    Bits left;
    Bits right;
    std::array<EdgeMask, max_n * max_n> conflict{};
    std::array<int, 2 * max_n> path{};
    std::uint64_t oriented = 0;
    std::uint64_t fixed = 0;
    std::array<std::uint64_t, 3> same_side_ends{};
    bool examples;

    Enumerator(int size, bool show) :
        n(size), end(2 * size - 1), left((Bits{1} << size) - 1),
        right(left << size), examples(show) {
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < n; ++j)
                for (int k = 0; k < n; ++k)
                    for (int l = 0; l < n; ++l)
                        if ((i - k) * (j - l) < 0) {
                            const int e = k * n + l;
                            conflict[i * n + j][e / 64] |= std::uint64_t{1} << (e % 64);
                        }
    }

    void search(int depth, int last, Bits unused, bool previous_same, EdgeMask blocked) {
        if (unused == 0) {
            if (oriented == UINT64_MAX) throw std::overflow_error("oriented count overflow");
            ++oriented;
            ++same_side_ends[(path[1] < n) + (path[end - 1] >= n)];
            int i = 1;
            while (i < n && path[i] + path[end - i] == end) ++i;
            fixed += i == n;
            if (examples) {
                for (int k = 0; k <= end; ++k) std::cerr << path[k] + 1;
                std::cerr << '\n';
            }
            return;
        }

        const bool from_left = last < n;
        Bits candidates = unused;
        if (unused != (Bits{1} << end)) candidates &= ~(Bits{1} << end);
        if (previous_same) candidates &= from_left ? right : left;
        while (candidates != 0) {
            const int next = std::countr_zero(candidates);
            const Bits bit = Bits{1} << next;
            candidates &= candidates - 1;
            const bool same = from_left == (next < n);
            path[depth] = next;
            if (same) {
                search(depth + 1, next, unused ^ bit, true, blocked);
                continue;
            }
            // Right eyelets are stored in reverse height order (OEIS labels).
            const int edge = from_left ? last * n + (end - next) : next * n + (end - last);
            if (blocked[edge / 64] & (std::uint64_t{1} << (edge % 64))) continue;
            EdgeMask next_blocked = blocked;
            for (int k = 0; k < (n * n + 63) / 64; ++k) next_blocked[k] |= conflict[edge][k];
            search(depth + 1, next, unused ^ bit, false, next_blocked);
        }
    }
};

int parse_n(const char* argument) {
    std::size_t used = 0;
    const std::string input(argument);
    const int n = std::stoi(input, &used);
    if (used != input.size() || n < 2 || n > max_n)
        throw std::invalid_argument("n must be in 2..16");
    return n;
}
}

int main(int argc, char** argv) {
    try {
        const int first = argc > 1 ? parse_n(argv[1]) : 3;
        const int last = argc > 2 ? parse_n(argv[2]) : first;
        if (argc > 3 || last < first) throw std::invalid_argument("usage: count [first [last]]");
        for (int n = first; n <= last; ++n) {
            Enumerator counter(n, n == 3);
            counter.search(1, 0, (counter.left | counter.right) ^ 1, false, {});
            const auto a = counter.oriented / 2 + counter.fixed / 2 + (counter.oriented & 1);
            std::cout << n << ' ' << a << ' ' << counter.oriented << ' ' << counter.fixed;
            for (auto count : counter.same_side_ends) std::cout << ' ' << count;
            std::cout << std::endl;
        }
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
