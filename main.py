
from dotenv import load_dotenv
from facade import CrewFacade

load_dotenv()
facade= CrewFacade()
result= facade.run("AWS lambda")
print(result)