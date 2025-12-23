import argparse
import subprocess
import re
import json
import statistics
import time
import matplotlib.pyplot as plt


def do_ping(target, count, wait):
    output_lines = []
    for _ in range(count):
        try:
            result = subprocess.run(
                ["ping", "-c", "1", target],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                check=True
            )
            output_lines.extend(result.stdout.splitlines())
        except subprocess.CalledProcessError as e:
            print(f"Error running ping: {e.stderr}")
        time.sleep(wait)
    return output_lines

def parse_ping_output(lines):
    rtts = []
    pattern = re.compile(r"time[=<]?\s*([\d\.]+)\s*ms", re.IGNORECASE)
    for line in lines:
        match = pattern.search(line)
        if match:
            try:
                val = match.group(1)
                if "<" in line:  
                    rtts.append(0.5)
                else:
                    rtts.append(float(val))
            except ValueError:
                continue
    return rtts

def calculate_metrics(rtts):
    if not rtts:
        return {}
    return {
        "average": round(sum(rtts) / len(rtts), 3),
        "minimum": min(rtts),
        "maximum": max(rtts),
        "median": statistics.median(rtts)
    }

def save_plot(rtts, target, output_file):
    if not rtts:
        print("No RTT data to plot.")
        return

    plt.figure(figsize=(8, 6))

    plt.boxplot(
        rtts,
        vert=True,
        patch_artist=True,
        boxprops=dict(facecolor='lightblue', color='blue'),
        medianprops=dict(color='red', linewidth=2),
        whiskerprops=dict(color='blue'),
        capprops=dict(color='blue'),
        flierprops=dict(marker='o', color='black', alpha=0.6)
    )

    plt.title(f"Ping RTT Distribution ({target})")
    plt.ylabel("Latency (ms)")
    plt.xticks([1], ['Pings'])
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    plt.savefig(output_file, format='pdf')
    plt.close()
    print(f"Saved boxplot to {output_file}")


def save_json(rtts, target, output_file, compat=False):
    if not rtts:
        print("No RTT data collected.")
        return
    
    if compat:
        stats = {
            "hop": 0,
            "hosts": [[target, f"({target})"]],
            "min": min(rtts),
            "max": max(rtts),
            "avg": sum(rtts) / len(rtts),
            "med": statistics.median(rtts)
        }
        data = [stats]
    else:
        data = calculate_metrics(rtts)

    with open(output_file, "w") as f:
        json.dump(data, f, indent=4)
    print(f"Saved results to {output_file}")  

def main():
    parser = argparse.ArgumentParser(description="Ping Statistics Tool (Windows)")
    parser.add_argument("-t", "--target", required=True, help="Target hostname or IP")
    parser.add_argument("-m", "--maxpings", type=int, default=10, help="Number of ping packets")
    parser.add_argument("-d", "--wait", type=float, default=1.0, help="wait between packets (seconds)")
    parser.add_argument("-o", "--output", default="pingstats.json", help="Output JSON file")
    parser.add_argument("-g", "--graph", default="pingstats.pdf", help="Output PDF graph file")
    parser.add_argument("--compat", action="store_true", help="Save JSON in traceroute-style format")
    args = parser.parse_args()

    print(f"Starting ping to {args.target}...")
    lines = do_ping(args.target, args.maxpings, args.wait)
    rtts = parse_ping_output(lines)

    print("\nRTTs collected:")
    for i, rtt in enumerate(rtts, 1):
        print(f"Ping {i}: {rtt:.3f} ms")

    save_json(rtts, args.target, args.output, args.compat)
    save_plot(rtts, args.target, args.graph)

if __name__ == "__main__":
    main()
