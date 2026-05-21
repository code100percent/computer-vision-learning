import cv2
import face_recognition as FR
import time

font = cv2.FONT_HERSHEY_SIMPLEX
donald_image = FR.load_image_file(r"D:\dev\ai_lessons_opencv\demoImages\known\Donald Trump.jpg")
faceLoc = FR.face_locations(donald_image)[0]
donaldEnc = FR.face_encodings(donald_image)[0]

nancy_image = FR.load_image_file(r"D:\dev\ai_lessons_opencv\demoImages\known\Nancy Pelosi.jpg")
faceLoc = FR.face_locations(nancy_image)[0]
nancyEnc = FR.face_encodings(nancy_image)[0]

knownEncodings = [donaldEnc, nancyEnc]
knownNames = ["Donald Trump", "Nancy Pelosi"]

unknownFaceImage = FR.load_image_file(r'D:\dev\ai_lessons_opencv\demoImages\unknown\u2.jpg')
output_img = cv2.cvtColor(unknownFaceImage, cv2.COLOR_RGB2BGR)
FaceLocations = FR.face_locations(unknownFaceImage)
unknownEncodings = FR.face_encodings(unknownFaceImage)

for faceLocation, unknownEncoding in zip(FaceLocations, unknownEncodings):
    top, right, bottom, left = faceLocation
    cv2.rectangle(output_img, (left, top), (right, bottom), (0, 255, 0), 2)

    matches = FR.compare_faces(knownEncodings, unknownEncoding)
    name = "Unknown Person"
    print(matches)
    if True in matches:
        index = matches.index(True)
        name = knownNames[index]
    cv2.putText(output_img, name, (left, top - 10), font, 0.5, (0, 255, 0), 1)

cv2.imshow("Face Recognition", output_img)
cv2.waitKey(5000)
cv2.destroyAllWindows()

    
        





    

