#my system is encountering some errors and an application control policy is preventing the program from running. I am pretty sure this works though.
import cv2
import matplotlib.pyplot as plt

image_path = ("mysterious.jpg") 
image = cv2.imread(image_path)

if image is None:
    raise FileNotFoundError(f"Could not load image from {image_path}")

height, width = image.shape[:2]

color = (0, 255, 0)
thickness = 2
y_position = height // 2

cv2.arrowedLine(image, (0, y_position), (width, y_position), color, thickness, tipLength=0.03)

cv2.arrowedLine(image, (width, y_position), (0, y_position), color, thickness, tipLength=0.03)

text = f"{width} px"
font = cv2.FONT_HERSHEY_SIMPLEX
font_scale = 0.7
text_thickness = 2

(text_width, text_height), _ = cv2.getTextSize(text, font, font_scale, text_thickness)
text_x = (width - text_width) // 2
text_y = y_position - 10

cv2.putText(image, text, (text_x, text_y), font, font_scale, color, text_thickness, cv2.LINE_AA)

output_path =  ("annotated_input.jpg")
cv2.imwrite(output_path, image)