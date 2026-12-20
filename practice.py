import cv2
import numpy as np
import matplotlib.pyplot as plt
from skimage.feature import local_binary_pattern
from scipy.signal import wiener

###########   Median Blur    #############
# Image = cv2.imread("Image.jpg")


# Updated_Image = cv2.medianBlur(Image,ksize=9)


# cv2.imshow("Image Before Update" , Image)
# cv2.imshow("Image After Update" , Updated_Image)

# cv2.waitKey(0)
# cv2.destroyAllWindows()





###########   Brightness & Contrast    #############

# Image = cv2.imread("Image.jpg")

# Alpha = 2
# Beta = 80

# Updated_Image = cv2.convertScaleAbs(Image,alpha=Alpha,beta=Beta)

# cv2.imshow("Image Before Update" , Image)
# cv2.imshow("Image After Update" , Updated_Image)

# cv2.waitKey(0)
# cv2.destroyAllWindows()



###########   Transition (Shift)   #############

# Image = cv2.imread("Image.jpg")

# Rows,columns = Image.shape[:2]
# cv2.imshow("Before Update",Image  )


# T_X = 50
# T_Y = 100


# Transition_Matrix = np.float32([[1,0,T_X] , [0,1,T_Y]])

# New_Image_Position = cv2.warpAffine(Image,Transition_Matrix,(Rows,columns))


# cv2.imshow("AFter Update",New_Image_Position)

# cv2.waitKey(0)
# cv2.destroyAllWindows()









###########   Drowing Line    #############
# White_Blank = np.ones((500,500,3),dtype=np.uint8) * 255



# Start_Point = (50,100)
# End_Point = (450,400)
# Color = (255,0,0)
# Thickness = 3


# cv2.line(White_Blank,Start_Point,End_Point,Color,Thickness,lineType=60)

# cv2.imshow("AFter Update",White_Blank)

# cv2.waitKey(0)
# cv2.destroyAllWindows()




###########   Drowing Rectangle    #############
# White_Blank = np.ones((500,500,3),dtype=np.uint8) * 255



# Start_Point_Top_Left = (50,100)
# End_Point_Buttom_Right = (450,400)
# Color = (255,0,0)
# Thickness = 3


# cv2.rectangle(White_Blank,Start_Point_Top_Left,End_Point_Buttom_Right,Color,Thickness,lineType=60)

# cv2.imshow("AFter Update",White_Blank)

# cv2.waitKey(0)
# cv2.destroyAllWindows() 





###########   Drowing Circle    #############
# White_Blank = np.ones((500,500,3),dtype=np.uint8) * 255


# Cneter_Cordinates = (250,250)
# Redius = 200
# Color = (255,0,0)
# Thickness =   12


# cv2.circle(White_Blank,Cneter_Cordinates,Redius,Color,thickness=Thickness,lineType=60)

# cv2.imshow("AFter Update",White_Blank)

# cv2.waitKey(0)
# cv2.destroyAllWindows()



###########   Drowing rectange Without Clipping    #############
# White_Blank = np.ones((500,500,3),dtype=np.uint8) * 255



# Start_Point_Top_Left = (100,100)
# End_Point_Buttom_Right = (350,350)
# Color = (255,0,0)
# Thickness = 3


# cv2.rectangle(White_Blank,Start_Point_Top_Left,End_Point_Buttom_Right,Color,Thickness,lineType=60)
# cv2.line(White_Blank,(50,50),(400,400),color=Color,thickness=Thickness,lineType=60)
# cv2.line(White_Blank,(150, 50), (150, 450),color=(0,150,255 ),thickness=Thickness,lineType=60)


# cv2.imshow("With Clipping",White_Blank)

# cv2.waitKey(0)
# cv2.destroyAllWindows() 



# White_Blank = np.ones((500,500,3),dtype=np.uint8)
# x_min, y_min = 100, 100
# x_max, y_max = 300, 300
# cv2.rectangle(White_Blank, (100, 100), (300, 300), (0, 255, 0), 2)





# x1, y1 = 50, 50
# x2, y2 = 350, 350
# if x1 < x_min : x1 = x_min
# if y1 < y_min : y1 = y_min

# if x2 > x_max : x2 = x_max
# if y2 > y_max : y2 = y_max
# cv2.line(White_Blank, (x1,y1),(x2,y2),(255,0,0),2)




# x1 , y1 = 150,50
# x2 , y2 = 150,350

# if x1 < x_min : x1 = x_min
# if y1 < y_min : y1 = y_min

# if x2 > x_max : x2 = x_max
# if y2 > y_max : y2 = y_max
# cv2.line(White_Blank, (x1,y1),(x2,y2),(0,0,255),2)

# cv2.imshow("I don't know " , White_Blank)

# cv2.waitKey(0)
# cv2.destroyAllWindows()




###########   Rotate A Shape    #############

# White_Blank = np.ones((300,300,3),dtype=np.uint8) * 255
# cv2.rectangle(White_Blank,(100, 100), (200, 200), (0, 255, 0), -1)


# Center = (White_Blank.shape[1] // 2 , White_Blank.shape[0] // 2)
# Angle = 55
# scale = 1.0


# Rotation_Matrix = cv2.getRotationMatrix2D(Center,Angle,scale)
# Updated_Image = cv2.warpAffine(White_Blank,Rotation_Matrix,(White_Blank.shape[0],White_Blank.shape[1]))

# cv2.imshow("original",White_Blank)
# cv2.imshow("updated one",Updated_Image)

# cv2.waitKey(0)
# cv2.destroyAllWindows()






###########   Convert 8 to 24 Bits    #############
# Image = cv2.imread("Image.jpg",cv2.IMREAD_GRAYSCALE)
# RGP_Image = cv2.cvtColor(Image,cv2.COLOR_GRAY2RGB)


# RGP_Image[:,:,0] = 0
# RGP_Image[:,:,1] = 0

# BGR = cv2.cvtColor(RGP_Image,cv2.COLOR_RGB2BGR)


# cv2.imshow("Image",Image)
# cv2.imshow("RGP",RGP_Image)
# cv2.imshow("BGR",BGR)

# cv2.waitKey(0)
# cv2.destroyAllWindows()


###########   Convert 24 to 8   #############
# Image =cv2.imread("Image.jpg")
# Gray_Image = cv2.cvtColor(Image,cv2.COLOR_BGR2GRAY)

# cv2.imshow("Original" , Image)
# cv2.imshow("8 bits" , Gray_Image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()



###########   Image modify (Hue)   #############
# Image = cv2.imread("Image.jpg",cv2.COLOR_BGR2HSV)


# hue_shift = int(input("Enter your hue level between (0 , 179)"))

# hue_Image = Image[:,:,0]

# hue_Image = hue_Image + hue_shift % 180
# Image[:,:,0] = hue_Image

# modified_Image = cv2.cvtColor(Image,cv2.COLOR_HSV2BGR)

# cv2.imshow("Original" , Image)
# cv2.imshow("updated" , modified_Image)

# cv2.waitKey(0)
# cv2.destroyAllWindows()


###########   Image modify (Satorization)   #############

# Image = cv2.imread("Image.jpg",cv2.COLOR_BGR2HSV)

# Satorization_Level = float(input("Enter your satorization level please : "))
# Satorization_Level_Image = Image[:,:,1]
# Satorization_Level_Image = np.clip(Satorization_Level_Image * Satorization_Level , 0,255 )

# Image[:,:,1] = Satorization_Level_Image

# modified_Image = cv2.cvtColor(Image, cv2.COLOR_HSV2BGR)

# cv2.imshow("Original" , Image)
# cv2.imshow("updated" , modified_Image)

# cv2.waitKey(0)
# cv2.destroyAllWindows()
 


###########   Image modify (Value)   #############

# Image = cv2.imread("Image.jpg")

# HSV_Image = cv2.cvtColor(Image,cv2.COLOR_BGR2HSV)

# Value_Image = HSV_Image[:,:,2]

# Input_Value = int(input("Enter your level value : "))

# Value_Image = np.clip(Value_Image + Input_Value , min = 0 , max = 255)
# HSV_Image[:,:,2] = Value_Image

# modified_Image = cv2.cvtColor(HSV_Image,cv2.COLOR_HSV2BGR)


# cv2.imshow("Original" , Image)
# cv2.imshow("updated" , modified_Image)

# cv2.waitKey(0)
# cv2.destroyAllWindows()


###########   RLE    #############
# def rle_Endcoding(data):
#     encoding = ''
#     prev_char = ''
#     count = 1  

#     for char in data:
#         if prev_char != char:
#             if prev_char:
#                 encoding += str(count) + prev_char
#             count = 1       
#             prev_char = char  
#         else:
#             count += 1

#     encoding += str(count) + prev_char

#     return encoding


# data = "AAAABBBCCD"
# value = rle_Endcoding(data)
# print(value)  


###########   RLE Decoding    #############

# def rle_Decoding(data):
#   Decoding = ''
#   count = ''

#   for char in data:
#     if char.isdigit():
#       count += char
#     else:
#       Decoding += char * int(count)
#       count = ''

#   return Decoding


# data = "4A3B2C1D"
# value = rle_Decoding(data)
# print(value)  




###########   LBP    #############
# Image = cv2.imread("Image.jpg",cv2.IMREAD_GRAYSCALE)

# Redius = 1
# Points_Number = 8


# lbp = local_binary_pattern(
#   Image,
#   Redius,
#   Points_Number,
#   method = "uniform"
# )

# n_bins = Points_Number + 2


# hist_lbp = np.histogram(
#   lbp.ravel(),
#   bins = np.arange(0,n_bins + 1),
#     range=(0, n_bins)
# )




###########   Wiener    #############

# Image = cv2.imread("Image.jpg",cv2.IMREAD_GRAYSCALE)

# Filterd = wiener(Image.astype(np.float32),mysize = (5,5))


# Filterd = np.clip(Image,0,255).astype(np.uint8)

# cv2.imshow("Original" , Image)
# cv2.imshow("Filterd",Filterd)

# cv2.waitKey(0)
# cv2.destroyAllWindows()




###########   lbp    #############


Image = cv2.imread("Image.jpg",cv2.IMREAD_GRAYSCALE)

Redius = 1
Points_Number = 8 * Redius

lbp = local_binary_pattern(Image,Redius,Points_Number,method='uniform')

lbp_Histogram,_ = np.histogram(lbp.ravel(),bins = np.arange(0,Points_Number + 3))


lbp_Histogram = lbp_Histogram.astype(float)
lbp_Histogram /=(lbp_Histogram.sum() + 1e-6)







Figer , Axis = plt.subplots(1,2,figsize=(12,6))

Axis[0].imshow(Image,cmap = 'gray')
Axis[0].set_title("Original Image")
Axis[0].axis("off")


Axis[1].imshow(lbp,cmap='gray')
Axis[1].set_title("LBP Image")
Axis[1].axis("off")


plt.figure(figsize=(8,6))

plt.bar(np.arange(len(lbp_Histogram)),lbp_Histogram,  color= 'red')

plt.title("Local Binary Patterns")
plt.xlabel("LBP Prototype #")
plt.ylabel("% of Pixels")

plt.show()