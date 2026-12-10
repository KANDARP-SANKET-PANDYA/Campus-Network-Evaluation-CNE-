import os
import pandas as pd
import matplotlib.pyplot as plt

DATA_DIR = "data"
FIG_DIR = "figures"
os.makedirs(FIG_DIR, exist_ok=True)


def plot_exp1():
    path = os.path.join(DATA_DIR, "exp1_broadcast_rtt.csv")
    if not os.path.exists(path):
        print("Skipping Exp 1: data/exp1_broadcast_rtt.csv not found yet.")
        return
    df = pd.read_csv(path)
    summary = df.groupby("topology")["avg_rtt_ms"].agg(["mean", "std"]).reset_index()
    plt.figure(figsize=(6, 4), dpi=200)
    plt.bar(summary["topology"], summary["mean"], yerr=summary["std"], capsize=5, color=["#A0AEC0", "#2B6CB0"])
    plt.ylabel("Average RTT (ms)")
    plt.title("Experiment 1: Flat Baseline vs. Segmented OSPF RTT")
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "exp1_rtt_comparison.png"))
    plt.close()


def plot_exp2():
    path = os.path.join(DATA_DIR, "exp2_rip_vs_ospf.csv")
    if not os.path.exists(path):
        print("Skipping Exp 2: data/exp2_rip_vs_ospf.csv not found yet.")
        return
    df = pd.read_csv(path)
    summary = df.groupby("protocol")["convergence_sec"].agg(["mean", "std"]).reset_index()
    plt.figure(figsize=(6, 4), dpi=200)
    plt.bar(summary["protocol"], summary["mean"], yerr=summary["std"], capsize=5, color=["#DD6B20", "#2B6CB0"])
    plt.ylabel("Link-Failure Convergence Time (s)")
    plt.title("Experiment 2: RIPv2 vs. OSPF Failover Convergence")
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "exp2_rip_vs_ospf_convergence.png"))
    plt.close()


def plot_exp3():
    path = os.path.join(DATA_DIR, "exp3_failover_trials.csv")
    if not os.path.exists(path):
        print("Skipping Exp 3: data/exp3_failover_trials.csv not found yet.")
        return
    df = pd.read_csv(path)
    summary = df.groupby("fault_type")["recovery_sec"].agg(["mean", "std"]).reset_index()
    plt.figure(figsize=(7, 4), dpi=200)
    plt.bar(summary["fault_type"], summary["mean"], yerr=summary["std"], capsize=5, color="#2C5282")
    plt.ylabel("Recovery Time (s)")
    plt.title("Experiment 3: Redundancy Failover Recovery Across Faults")
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "exp3_failover_recovery.png"))
    plt.close()


if __name__ == "__main__":
    plot_exp1()
    plot_exp2()
    plot_exp3()
    print("Plot generation pass complete.")
