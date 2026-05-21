import cv2
import face_recognition as fr
import pickle
from os_tut import famousPeople_face_recognition_model

with open('famous_people_model.pkl','rb') as file:
    famous_people_face_reco_model = pickle.load(file)
print(famous_people_face_reco_model.names)

img = fr.load_image_file(r'D:\dev\ai_lessons_opencv\demoImages\unknown\u2.jpg')
output_img = cv2.cvtColor(img,cv2.COLOR_RGB2BGR)
face_positions = fr.face_locations(img)
encodings = fr.face_encodings(img)

for face_position,encoding in zip(face_positions,encodings):
    top, right, bottom, left = face_position
    cv2.rectangle(output_img,(left,top),(right,bottom),(255,0,0),2)
    
    name = 'unknown'
    matches = fr.compare_faces(
        famous_people_face_reco_model.encodings,
        encoding
    )
    print(matches)
    if True in matches:
        index = matches.index(True)
        name = famous_people_face_reco_model.names[index]
    
    cv2.putText(output_img,name,(left,top-10),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,0,255),1)

cv2.imshow('mywindow',output_img)
# cv2.resizeWindow('mywindow',640,360)
cv2.waitKey(100000)
    

