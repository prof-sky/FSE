import subprocess


def sum_quadrates(values):
    args = ["./quadrat"] + [str(v) for v in values]
    proc = subprocess.run(args, capture_output=True, text=True, check=True)
    return float(proc.stdout.strip())


if __name__ == "__main__":
    print(sum_quadrates([1, 2, 3]))  # 14.0
