import cv2
import face_recognition as fr
import os
font = cv2.FONT_HERSHEY_SIMPLEX

folder_path = 'D:/dev/ai_lessons_opencv/homepeople/'
known_encodings = []
names = []
for photo in os.listdir(folder_path):
    path = os.path.join(folder_path,photo)
    print(path)
    face_img = fr.load_image_file(path)
    face_position = fr.face_locations(face_img)[0]
    face_encoding = fr.face_encodings(face_img)[0]
    known_encodings.append(face_encoding)
    names.append(photo.split('.')[0])

print(names)

width=640
height=360
cam=cv2.VideoCapture(0,cv2.CAP_DSHOW)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT,height)
cam.set(cv2.CAP_PROP_FPS, 30)
cam.set(cv2.CAP_PROP_FOURCC,cv2.VideoWriter_fourcc(*'MJPG'))
while True:
    ignore,  frame = cam.read()
    rgb_frame = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    face_positions = fr.face_locations(frame)
    face_encodings = fr.face_encodings(frame)
    print(face_positions)
    for face_position,face_encoding in zip(face_positions,face_encodings):
        top, right, bottom, left = face_position
        print(face_position)
        person_name = 'unKnown'
        cv2.rectangle(frame,(left,top),(right,bottom),(255,0,0),2)
        matches = fr.compare_faces(known_encodings,face_encoding)
        print(matches)
        if True in matches:
            index = matches.index(True)
            name = names[index]
        cv2.putText(frame,name,(left,top-5),font,0.5,(0,0,255),1)
        print(name)
    
    cv2.imshow('my WEBcam', frame)
    cv2.moveWindow('my WEBcam',0,0)
    if cv2.waitKey(1) & 0xff ==ord('q'):
        break
cam.release()