// Exact certificate for the accompanying restricted Erdős–Surányi theorem.
// Build with c++ -O2 -std=c++17 erdos708_certificate.cpp -o verify708
// Run with ./verify708. No input, external data, or third-party libraries.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>

struct Labels {
    int large = 0, small = 0;
};

std::vector<Labels> build_labels(int end) {
    // The full prime powers of a are pairwise coprime and their product is a.
    std::vector<std::vector<int>> blocks(end);
    for (int p = 2; p < end; ++p) {
        if (!blocks[p].empty()) continue;
        for (int a = p; a < end; a += p) {
            int remaining = a / p;
            int power = p;
            while (remaining % p == 0) {
                remaining /= p;
                power *= p;
            }
            blocks[a].push_back(power);
        }
    }
    std::vector<Labels> keys(end);
    for (int a = 2; a < end; ++a) {
        const auto& powers = blocks[a];
        int size = static_cast<int>(powers.size());
        if (size < 3) continue;
        std::pair<int,int> best{a, a};
        // Leave the last block in the complement to visit each bipartition once.
        for (int mask = 1; mask < (1 << (size - 1)); ++mask) {
            int product = 1, count = 0;
            for (int j = 0; j < size - 1; ++j) {
                if ((mask & (1 << j)) != 0) {
                    product *= powers[j];
                    ++count;
                }
            }
            int x = count >= 2 ? product : 0;
            int y = size - count >= 2 ? a / product : 0;
            best = std::min(best, std::make_pair(std::max(x,y), std::min(x,y)));
        }
        keys[a] = {best.first, best.second};
    }
    return keys;
}

int ceiling_quotient(std::int64_t value, std::int64_t divisor) {
    return static_cast<int>((value + divisor - 1) / divisor);
}

bool can_belong(int length, int threshold, int anchor, int label) {
    if (label < anchor || length / label >= threshold) return false;
    auto common = std::lcm<std::int64_t>(anchor, label);
    int union_bound = length / anchor + length / label - ceiling_quotient(length, common);
    return union_bound < threshold;
}

int capacity(int first, int second, int source_limit) {
    return std::min(first, source_limit) + std::min(second, source_limit);
}

struct Counts {
    int first = 0, second = 0;
};

Counts count_for_anchor(int length, int threshold, int anchor,
                        const std::vector<Labels>& active) {
    Counts count;
    for (auto pair : active) {
        bool large = can_belong(length, threshold, anchor, pair.large);
        bool small = can_belong(length, threshold, anchor, pair.small);
        count.first += large || small;
        count.second += large && small;
    }
    return count;
}

int main() {
    constexpr int source_limit = 44, max_t = 2 * source_limit;
    const auto keys = build_labels(max_t * max_t * max_t);
    std::int64_t lengths_checked = 0, refined_lengths = 0, exceptions = 0;
    for (int t = 1; t <= max_t; ++t) {
        const int end = t*t*t;
        std::vector<int> first_change(end + 1), second_change(end + 1), possible;
        for (int a = 2; a < end; ++a) {
            auto key = keys[a];
            // Label h has floor(M/h) < t for exactly a <= M < t*h.
            if (t * key.large > a) {
                possible.push_back(a);
                ++first_change[a];
                --first_change[t * key.large];
            }
            if (t * key.small > a) {
                ++second_change[a];
                --second_change[t * key.small];
            }
        }
        int first = 0, second = 0;
        for (int length = 2; length < end; ++length) {
            ++lengths_checked;
            first += first_change[length];
            second += second_change[length];
            if (capacity(first, second, source_limit) < t) continue;
            ++refined_lengths;
            std::vector<Labels> active;
            std::set<int> anchors;
            for (int a : possible) {
                if (a > length) break;
                auto key = keys[a];
                if (t * key.large <= length) continue;
                if (t * key.small <= length) key.small = 0;
                active.push_back(key);
                anchors.insert(key.large);
                if (key.small > 0) anchors.insert(key.small);
            }
            for (int anchor : anchors) {
                auto count = count_for_anchor(length, t, anchor, active);
                if (capacity(count.first, count.second, source_limit) >= t) {
                    if (length < 429 || length > 431 || t != 47 || anchor != 15
                        || count.first != 44 || count.second != 3) {
                        std::cerr << "Unexpected exception at " << length << ", "
                                  << t << ", " << anchor << '\n';
                        return 1;
                    }
                    // There are exactly 47 marked occurrences. A 47-member
                    // failed family would have to contain all of them.
                    for (int required : {15, 18, 22}) {
                        bool found = false;
                        for (auto key : active) {
                            if ((key.large == required || key.small == required)
                                && can_belong(length, t, anchor, required)) found = true;
                        }
                        if (!found) return 1;
                    }
                    int triple_bound = length/15 + length/18 + length/22
                        - ceiling_quotient(length, std::lcm(15,18))
                        - ceiling_quotient(length, std::lcm(15,22))
                        - ceiling_quotient(length, std::lcm(18,22));
                    if (triple_bound < t) return 1;
                    std::cout << "M=" << length << ": " << count.first + count.second
                              << " marked entries, triple union >= " << triple_bound << '\n';
                    ++exceptions;
                }
            }
        }
    }
    std::cout << "PASS: " << lengths_checked << " (M,t) pairs, "
              << refined_lengths << " requiring the pair-union check.\n";

    return exceptions == 3 ? 0 : 1;
}
