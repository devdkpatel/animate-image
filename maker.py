from PIL import Image, ImageSequence

# Load the base image and the animated GIF
base_image_path = "sample.jpg"        # Your static image
gif_path = "giphyy-1.gif"             # Your animated GIF

# Open the base image and GIF
base_image = Image.open(base_image_path).convert("RGBA")
gif = Image.open(gif_path)

# Resize base image to match GIF size (optional, but needed if dimensions differ)
base_image = base_image.resize(gif.size)

# Prepare the frames
frames = []
for frame in ImageSequence.Iterator(gif):
    frame = frame.convert("RGBA")  # Ensure frame supports transparency
    combined = Image.alpha_composite(base_image, frame)
    frames.append(combined)

# Save the output as a new animated GIF
output_path = "combined_output.gif"
frames[0].save(
    output_path,
    save_all=True,
    append_images=frames[1:],
    duration=gif.info.get("duration", 100),
    loop=gif.info.get("loop", 0),
    disposal=2
)

print("Saved:", output_path)
