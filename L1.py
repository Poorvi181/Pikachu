import cv2,os

a=cv2.imread("Pika.png",1)
cv2.imshow("Pikachu",a)
cv2.waitKey(0)

b=cv2.imread("Pika.png",0)
cv2.imshow("Pikachu",b)
cv2.waitKey(0)

c=cv2.imread("Pika.png",-1)
cv2.imshow("Pikachu",c)
cv2.waitKey(0)
path1=r"C:\\Users\\Admin\\OneDrive\\Desktop\\Open CV\\Pika.png"
path2=r"C:\\Users\\Admin\\OneDrive\\Desktop"
d=cv2.imread(path1)
#chdir- change directory
os.chdir(path2)
print(os.listdir(path1))
file="Pikachu.png"
cv2.imwrite(file,d)
# There are 3 parameters to read an image - 
#cv2.IMREAD_COLOR (1) => Specify to load the image in color
#cv2.IMREAD_GRAYSCALE (0) => Specify to load the image in grayscale / black & white
#cv2.IMREAD_UNCHANGED (-1) => Specify to load the image unchanged

cv2.destroyAllWindows()