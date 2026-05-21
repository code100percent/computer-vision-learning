import os 
import pickle
import face_recognition as fr

path = 'D:/dev/ai_lessons_opencv/demoImages/known'
class famousPeople_face_recognition_model: 
    encodings = []
    names = []

m = famousPeople_face_recognition_model()


if __name__ == '__main__':
    for root,dirs,files in os.walk(path):
        print('myworking folder (root)',root)
        print('dirs in root : ',dirs)
        print('files in root : ',files)
        for file in files:
            image_path = os.path.join(root,file)
            name = os.path.splitext(file)[0]
            print(name)
            print(image_path)
            faceimg = fr.load_image_file(image_path)
            face_encoding =  fr.face_encodings(faceimg)
            m.encodings.append(face_encoding)
            m.names.append(name)

    with open('famous_people_model.pkl','wb') as file:
        pickle.dump(m,file)

    with open('famous_people_model.pkl','rb') as file:
        famous_people_face_reco_model = pickle.load(file)
        print(famous_people_face_reco_model)
    print(famous_people_face_reco_model.names)
    print('done')