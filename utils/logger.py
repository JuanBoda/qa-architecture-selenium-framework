import logging
import sys

def get_logger(name):
    """
    Configures a reusable logger for the framework.
    Traceability is important in automation suites that run locally and in CI/CD.
    """
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        
        # Console output keeps local runs and CI logs easy to inspect.
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        
    return logger
