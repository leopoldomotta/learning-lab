# Main class
class Computer:
    def __init__(self, model, GPU_name, GPU_memory, CPU_name, CPU_cores, CPU_clock ):
        self.model = model
        self.GPU = self.GPU(GPU_name, GPU_memory)
        self.CPU = self.CPU(CPU_name, CPU_cores, CPU_clock)
    def show_config(self):
        print(f"Model: {self.model}")
        self.GPU.show_GPU()
        self.CPU.show_CPU()

    class GPU:  # Nested Class
        def __init__(self, name, memory_gb):
            self.name = name
            self.memory_gb = memory_gb
        def show_GPU(self):
            print(f"GPU: {self.name} - {self.memory_gb}")

    class CPU:  # Nested Class
        def __init__(self, CPU_name, CPU_cores, CPU_clock):
            self.CPU_name = CPU_name
            self.CPU_cores = CPU_cores
            self.CPU_clock = CPU_clock
        def show_CPU(self):
            print(f"CPU: {self.CPU_name} - {self.CPU_cores} cores - {self.CPU_clock} GHz ")

# Utility
PC1 = Computer("Lenovo Ideapad 3", "AMD Graphics", 16, "Ryzen 7", 8, 4.6)
PC1.show_config()

