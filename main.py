import matplotlib.pyplot as plt
import pandas as pd
import psutil


class ProcessMonitor:
    def __init__(self):
        self.processes = []
        for proc in psutil.process_iter(
            ["pid", "name", "cpu_percent", "memory_percent"]
        ):
            try:
                self.processes.append(proc.info)
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass
        self.df = pd.DataFrame(self.processes)

    def plot_top_cpu(self, top_n=10):
        df_cpu = self.df.sort_values(by="cpu_percent", ascending=False).head(top_n)
        plt.figure(figsize=(12, 5))
        plt.barh(df_cpu["name"], df_cpu["cpu_percent"], color="orange")
        plt.xlabel("CPU Usage (%)")
        plt.ylabel("Process")
        plt.title(f"Top {top_n} Processes by CPU Usage")
        plt.gca().invert_yaxis()
        plt.savefig(f"top_{top_n}_cpu.png")

    def plot_top_memory(self, top_n=10):
        df_mem = self.df.sort_values(by="memory_percent", ascending=False).head(top_n)
        plt.figure(figsize=(12, 5))
        plt.barh(df_mem["name"], df_mem["memory_percent"], color="green")
        plt.xlabel("Memory Usage (%)")
        plt.ylabel("Process")
        plt.title(f"Top {top_n} Processes by Memory Usage")
        plt.gca().invert_yaxis()
        plt.savefig(f"top_{top_n}_memory.png")


if __name__ == "__main__":
    monitor = ProcessMonitor()
    monitor.plot_top_cpu()
    monitor.plot_top_memory()
