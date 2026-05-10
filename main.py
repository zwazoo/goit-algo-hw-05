"""
String Search Algorithms Comparison
Boyer-Moore, KMP, and Rabin-Karp
"""

from timeit import timeit
from boyer_moore import boyer_moore_search
from kmp import kmp_search
from rabin_karp import rabin_karp_search


def load_article(filename, encoding):
    """Load article from file."""
    try:
        with open(filename, 'r', encoding=encoding) as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: {filename} not found")
        return None


def benchmark(algorithm, text, pattern):
    """Measure execution time (100 iterations)."""
    return timeit(lambda: algorithm(text, pattern), number=100) / 100 * 1000


def test_algorithms(article_name, filename, encoding, real_pattern, fake_pattern):
    """Test all algorithms on given article."""
    text = load_article(filename, encoding)
    if not text:
        return None
    
    print(f"\n{'='*75}")
    print(article_name)
    print(f"{'='*75}")
    
    algorithms = [
        ('Boyer-Moore', boyer_moore_search),
        ('KMP', kmp_search),
        ('Rabin-Karp', rabin_karp_search)
    ]
    
    # Real pattern test
    print(f"\nReal Pattern: '{real_pattern}'\n")
    print(f"{'Algorithm':<20} {'Time (ms)':<15} {'Found'}")
    print(f"{'-'*75}")
    
    real_times = {}
    for name, func in algorithms:
        time_ms = benchmark(func, text, real_pattern)
        found = func(text, real_pattern) != -1
        print(f"{name:<20} {time_ms:<15.6f} {found}")

        real_times[name] = time_ms
    
    # Fake pattern test
    print(f"\nFake Pattern: '{fake_pattern}'\n")
    print(f"{'Algorithm':<20} {'Time (ms)':<15} {'Found'}")
    print(f"{'-'*75}")
    
    fake_times = {}
    for name, func in algorithms:
        time_ms = benchmark(func, text, fake_pattern)
        found = func(text, fake_pattern) != -1
        print(f"{name:<20} {time_ms:<15.6f} {found}")
        
        fake_times[name] = time_ms

    # Combine results to find overall fastest
    combined_times = {}
    for name in real_times:
        combined_times[name] = (real_times[name] + fake_times[name]) / 2
    
    fastest_real = min(real_times, key=real_times.get)
    fastest_fake = min(fake_times, key=fake_times.get)
    fastest_overall = min(combined_times, key=combined_times.get)
    print(f"\nFastest (real): {fastest_real}")
    print(f"Fastest (fake): {fastest_fake}")
    print(f"Overall Fastest: {fastest_overall}")
    
    return {'real': real_times, 'fake': fake_times}


def main():
    real_pattern="структури даних"
    fake_pattern="бінарне дерево"
    
    # Article 1
    article_1 = test_algorithms(
        "Article 1: Search Algorithms",
        "data/article_1.txt",
        "cp1251",
        real_pattern,
        fake_pattern
    )
    
    # Article 2
    article_2 = test_algorithms(
        "Article 2: Data Structures",
        "data/article_2.txt",
        "utf-8",
        real_pattern,
        fake_pattern
    )
    
    # Summary
    if article_1 and article_2:
        print(f"\n{'='*75}")
        print("OVERALL RESULTS (Average)")
        print(f"{'='*75}")

        print(f"{'Algorithm':<20} {'Real Pattern (ms)':<20} {'Fake Pattern (ms)':<20} {'Total (ms)'}")
        print(f"{'-'*75}")
        
        algorithms = ['Boyer-Moore', 'KMP', 'Rabin-Karp']
        avg_real = {}
        avg_fake = {}
        avg_total = {}

        for algo in algorithms:
            avg_real[algo] = (article_1['real'][algo] + article_2['real'][algo]) / 2
            avg_fake[algo] = (article_1['fake'][algo] + article_2['fake'][algo]) / 2
            avg_total[algo] = (avg_real[algo] + avg_fake[algo]) / 2

        for algo in algorithms:
            print(f"{algo:<20} {avg_real[algo]:<20.6f} {avg_fake[algo]:<20.6f} {avg_total[algo]:<20.6f}")

        best_real = min(algorithms, key=lambda algo: avg_real[algo])
        best_fake = min(algorithms, key=lambda algo: avg_fake[algo])
        best_overall = min(algorithms, key=lambda algo: avg_total[algo])
        
        print(f"\nWINNER (Real Pattern): {best_real}")
        print(f"WINNER (Fake Pattern): {best_fake}")
        print(f"OVERALL WINNER: {best_overall}")

if __name__ == "__main__":
    main()