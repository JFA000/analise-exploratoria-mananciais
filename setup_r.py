import rpy2.robjects as robjects
from rpy2.robjects.packages import importr

def setup_r():
    print("Iniciando a configuração do ambiente R...")

    robjects.r('Sys.setenv(LANGUAGE="en")')
    robjects.r('Sys.setlocale("LC_ALL", "English")')

    setup_script = """
    install_if_missing <- function(package) {
      if (!requireNamespace(package, quietly = TRUE)) {
        install.packages(package, repos = "https://cloud.r-project.org")
      }
    }

    install_if_missing("remotes")

    if (!requireNamespace("mananciais", quietly = TRUE)) {
        remotes::install_github("beatrizmilz/mananciais", upgrade = "never", dependencies = TRUE)
    }
    """

    try:
        robjects.r(setup_script)
        importr('mananciais')
        print("Pacote configurado com sucesso!")
        
    except Exception as e:
        print(f"[ERRO] Falha no setup: {e}")

setup_r()