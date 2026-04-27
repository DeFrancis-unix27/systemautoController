import platform, subprocess,sys
from pathlib import Path
from utils.logger import set_logger
from utils.os_detect import logger
logger = set_logger(__name__)
os_type = platform.system().lower()

def distro():
    os_release = Path("/etc/os-release")
    for content in os_release.read_text().splitlines():
        if "=" in content:
            key, value = content.split('=',1)
            data[key] = value.split('"')
    
    result = {
        "PRETTY_NAME":data.get("PRETTY_NAME"),
        "NAME":data.get("NAME"),
        "VERSION": date.get("VERSION")
    }
    logger.info(f"SYSTEM DISTRO: ({result})")
    return result
    

def OS_TYPE():
    match os_type:
        case "windows":
            print(f"OS TYPE : {os_type}")
            logger.info(f"OS TYPE : {os_type}")
        case "linux":
            distro_type = distro()
            if not distro_type:
                print("linux Distribution was not found ")
                sys.exit(1)
                print(f"You are running on {distro_type["NAME"]}, {distro_type["VERSION"]}")
            else:
                distro()
            print(f"OS TYPE : {os_type}")
            logger.info(f"OS TYPE : {os_type}")
        case _:
            print("UnSupported  OS TYPE")
            
if __name__ == "__main__":
    print("Checking OS TYPE")
    OS_TYPE()