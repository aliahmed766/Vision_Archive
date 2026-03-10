from PIL import Image, ImageDraw

def create_dummy_image(filename, text):
    img = Image.new('RGB', (100, 100), color = (73, 109, 137))
    d = ImageDraw.Draw(img)
    d.text((10,10), text, fill=(255,255,0))
    img.save(f"images/{filename}")

create_dummy_image("bus_01.jpg", "Bus")
create_dummy_image("truck_02.png", "Truck")
create_dummy_image("car_03.webp", "Car")
create_dummy_image("rickshaw_04.jpg", "Rickshaw")
create_dummy_image("dog.jpg", "Dog")

