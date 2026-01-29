import sys
from pathlib import Path
import pytest
from payfactors.utils.readingJson import readJsonData

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
    
@pytest.fixture(scope="function")
def Credentials():
       
    credentials="payfactors/testData/credentials.json"
    testData=readJsonData(credentials)
    return testData
   
