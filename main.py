student_dictionary = {
'id1':{
    'name': "Zara",
    'grade':"8",
    'subjects':["Maths","Science","HIstory"]
    },
'id2':{
    'name': "Dave",
    'grade':"9",
    'subjects':["Maths","Science","HIstory","Hindi"]
    },
'id3':{
    'name': "Zara",
    'grade':"8",
    'subjects':["Maths","Science","HIstory"]
    },
'id4':{
    'name': "Sara",
    'grade':"10",
    'subjects':["Maths","Science","HIstory","Computer"]
    }
    }
result={}
for key,value in student_dictionary.items():
    if value not in result.values():
        result[key]=value
print(result)
