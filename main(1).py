#Import the necessary modules(labraries) 
import json, unittest, datetime

#use the open function to open read the three Json files 
with open("./data-1. json", "r") as f:
    jsonDatal = json.load(f)
with open("./data-2. json","r") as f:
    jsonData2 = json.load(f)
with open("./data-result, json", "r") as f:
    jsonExpectedResult = json.load(f)
    
#Convert Json data from format 1 to a unified format

def convertFromFormati (jsonObject):
#Spli the'Location' field using the '/' as the delimiter 
 LocatioParts=jsonObject['Location'].splIt('/')
 
#Create a dictionary for the unified format

result= {
    'deviceID': jsonObject['deviceID'],         #Extract deviveID
    'deviceType': jsonObject['deviceType'],     #Extract deviceType
    'timestamp': jsonObject['timestamp'],       #Extract timestamp
'Location': {
    'country': locationParts[0],#Extract the country from location
    'city': locationParts[1], #Extraci the city from Location
    'area': locationParts[2],#Extract the area from location
    'factory': locationParts[3],#Extract the factory fron location
    'section': locationParts[4]#Extract the section from Location
},
'data': {
    'status': jsonobject['operationStatus'], # copy the opertaionStatus as status
    'temperature': jsonObject['temp'] #copy the temp as temperature
}
}

    return result

#Convert Json data from format 2 to the unified fornat 
def convertFromFormat2 (jsonObject) :
#Convert the ISO timestamp to milliseconds since epoch
    date= datetime.datetime.strptime(jsonObject['timestamp'],   #Extract the ISO tinestamp
                                        '%Y-%n-%dT%H:%H: %S.jfZ')#ISO timestamp format
timestamp=round((date-datetime.datetime (1970, 1, 1)). total_seconds()*1000)# convert to milliseconds

#create a dictionary in thefunified format
result= {
    'deviceID': jsonObject['device']['id'],#Extract devive id
    'deviceTypex': jsonObject['device']['type'],#Extract device type
    'timestap': timestamp, #copy the converted timestamp
    'location': {
        'country': jsonObiect['country'],#Extract country
        'city': jsonObject['city'], #Extract city
        'area': jsonObject['area'],#Extract area
        'factory': jsonObject['factory'],#Extract factory
        'section': jsonObject['section']#Extract section
    },
        'data': jsonObject['data'] #copy the entire "data' field 
}
    return result

def main(jsonObject):
    
    result = {}
    
    if (jsonObject.get('device') == None):
        result = convertFromFormat1(jsonObject) #Convert from format 1
    else:
        result = convertFromFormat2(jsonObject) #Convert fro fornat 2
    return result
#Test cases using unitest
class TestSolution(unittest.TestCase):
    
    def test_sanity(self):
        #Convert Json data to python objects using json .loads and checks if they match

    result = json.loads(json.dumps(jsonExpectedResult))
    self.assertEqual( 
                     result,
                     jsonExpectedResult,
    )
    
def test_dataType1(self):
    #Convert the Json data from format 1 to unified formated compare the to the expected result

    result = main (jsonData1)
    self.assertEqual(
        result,
        jsonExpectedResult,
        'Converting from Type 1 failed'
    )
    
def test_dataType2(self):
    #Convert the Json data from format 2 to unified formated compare the to the expected result

    result = main (jsonData2)
    self.assertEqual(
        result,
        jsonExpectedResult,
        'Converting from Type 2 failed'
    )
    
if __name__ == '__main__':
    #run the unitest
    unittest.main()