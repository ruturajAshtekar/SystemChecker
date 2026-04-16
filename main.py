import platform
import sys
import psutil
import socket
var1 = input("Which scan do you want to do: ")

def normalScan():
    os = platform.uname().system
    version = platform.uname().version
    arch = platform.uname().machine
    ip = socket.gethostbyname(socket.gethostname())
    print(
    f'''
    Normal Scan:>
    <=====================================>
    [*]Oprating System\t: {os}
    [*]System Version\t: {version}
    [*]Architecture\t: {arch}
    [*]IP Address\t: {ip}\n'''
    )

def cpuInfo():
    physical = psutil.cpu_count(logical=False)
    threads = psutil.cpu_count(logical=True)
    cpufreq = psutil.cpu_freq()
    print(
        '<------------------------------------->\nw'
        'CPU Info: \n'
        f'Physical Core:\t{physical}\n'
        f'Thread Count:\t{threads}\n'
        f'CPU Frequency(Min):\t{cpufreq.min:.2f}Mhz\n'
        f'CPU Frequency(Max):\t{cpufreq.max:.2f}Mhz\n'
        f'CPU Frequency(Now):\t{cpufreq.current:.2f}Mhz\n'
        
    )



def fullSystemScan():
    os = platform.uname().system
    version = platform.uname().version
    arch = platform.uname().machine
    ip = socket.gethostbyname(socket.gethostname())
    physical = psutil.cpu_count(logical=False)
    threads = psutil.cpu_count(logical=True)
    cpufreq = psutil.cpu_freq()
    memoryInfo = str(round(psutil.virtual_memory().total / (1023**3)))
    memoryInfoUsed = str(round(psutil.virtual_memory().percent))
    print(
        f'''
        <=====================================>'
        General Info:> 
        <----------------->
        [*]Oprating System\t: {os}
        [*]System Version\t: {version}
        [*]Architecture\t\t: {arch}
        [*]IP Address\t\t: {ip}
        <=====================================>
         Full Info:> 
        <----------------->
        CPU Info:  
        [*]Physical Core\t: {physical} C
        [*]Thread Count\t\t: {threads} T
        [*]CPU Frequency(Min)\t: {cpufreq.min:.2f} Mhz
        [*]CPU Frequency(Max)\t: {cpufreq.max:.2f} Mhz
        <----------------->
        Memory Info:> 
        [*]Total Memory(RAM)\t: {memoryInfo}GB
        [*]Used Memory(RAM)\t: {memoryInfoUsed}% ({round(int(memoryInfoUsed) /int(memoryInfo)*100)})MB\n'''
        )


if 'nS' in var1:
    normalScan()
elif 'fS' in var1:
    fullSystemScan()
else :
    print("wrong input! try again...")
