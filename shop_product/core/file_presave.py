from os.path import basename, splitext
import random


def get_filename_ext(filepath):
    base_name = basename(filepath)
    name, ext = splitext(base_name)
    return name, ext


def upload_image_path(instance, filename):
    new_name = random.randint(8765, 27564231864)
    name, ext = get_filename_ext(filename)
    final_name = f'{instance.id}-{instance.title}--{new_name}{ext}'
    return f'products/{instance.store}/{instance.id}/{final_name}'
