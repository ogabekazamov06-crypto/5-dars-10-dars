# import time
# from multiprocessing import Process
# from concurrent.futures import  ProcessPoolExecutor
# import requests
# import os
# os.makedirs("images",exist_ok=True)
# # def generate_number():
# #     i = 1
# #     while True:
# #         print(i)
# #         i+=1
# #         if i == 10:
# #             print("dastur toxtadi")
# #             break
# #         time.sleep(1)
#
# # if __name__ == '__main__':
# #     pr1 = Process(target=generate_number)
# #     pr2 = Process(target=generate_number)
# #     pr1.start()
# #     pr2.start()
# #
# #     pr1.join()
# #     pr2.join()
#
# def image_download(img_url: str):
#     image_name = img_url.split("/")[-1]
#
#     print(f"{image_name} yuklanishni boshladi...")
#     content = requests.get(img_url).content
#     with open(f"images/{image_name}", mode="wb") as images:
#         image.write(content)
#     print(f"{image_name} yuklandi✅")
#
#
# images = [
#     "https://suret.pics/uploads/posts/2023-09/1695194779_1.jpg",
#     "https://suret.pics/uploads/posts/2023-09/1695194727_2-3.jpg",
#     "https://suret.pics/uploads/posts/2023-09/1695194769_2-4.jpg",
#     "https://suret.pics/uploads/posts/2023-09/1695194721_2-5.jpg",
#     "https://suret.pics/uploads/posts/2023-09/1695194797_2-6.jpg",
#     "https://suret.pics/uploads/posts/2023-09/1695194771_2-7.jpg",
#     "https://suret.pics/uploads/posts/2023-09/1695194782_2-8.jpg",
#     "https://suret.pics/uploads/posts/2023-09/1695194791_2-9.jpg",
#     "https://suret.pics/uploads/posts/2023-09/1695194756_2-10.jpg",
#     "https://suret.pics/uploads/posts/2023-09/1695194757_2-11.jpg",
#     "https://suret.pics/uploads/posts/2023-09/1695194709_2-12.jpg",
#     "https://suret.pics/uploads/posts/2023-09/1695194784_2-15.jpg"
# ]
# #
# #
# #
# # if __name__ == '__main__':
# #     proseccess = []
# #     i =0
# #     for image in images:
# #         pr= Process(target=image_download,args=(image,),name=f"Pr-{i}")
# #         pr.start()
# #         proseccess.append(pr)
# #         i+=1
# #     for pr in proseccess:
# #         pr.join()
#
# if __name__ == '__main__':
#     with ProcessPoolExecutor(max_workers=10) as executor:
#         executor.map(images_download,images)




