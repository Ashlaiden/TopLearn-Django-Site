from os.path import basename, splitext
import random


def get_filename_ext(filepath):
    base_name = basename(filepath)
    name, ext = splitext(base_name)
    return name, ext


def get_sender(instance):
    model_name = instance._meta.model_name
    name = str(model_name).lower()
    if name == 'productslider':
        return 'slider'
    elif name == 'product':
        return 'product'
    elif name == 'productgallery':
        return 'productgallery'
    elif name == 'sitesettings':
        return 'sitesettings'
    elif name == 'socialmedia':
        return 'socialmedia'


def upload_image_path(instance, filename):
    sender = get_sender(instance)
    new_name = random.randint(8765, 27564231864)
    name, ext = get_filename_ext(filename)
    final_name = f'{instance.id}-{instance.title}--{new_name}{ext}'
    if sender == 'slider':
        return f'slider/{instance.id}/{final_name}'
    elif sender == 'product':
        return f'products/{instance.store}/{instance.id}/{final_name}'
    elif sender == 'productgallery':
        return f'products/{instance.product.store}/{instance.product_id}/gallery-{final_name}'
    elif sender == 'sitesettings':
        return f'settings/site_settings/{instance.id}-{instance.site_name}/setting-{final_name}'
    elif sender == 'socialmedia':
        return f'settings/social_media/{instance.id}-{instance.title}/socialmedia-{final_name}'


# Create id
# def customize_id(instance_id):
#     number = 471582
#     final_id = instance_id + number
#     return final_id
#
# import uuid
#
# def custom_uuid():
#     generated_uuid = uuid.uuid4()
#     # Convert the UUID to a string
#     # uuid_str = str(generated_uuid)
#     # Replace or modify parts of the UUID string as needed
#     # modified_uuid_str = uuid_str.replace('-', '').upper()  # Remove dashes and convert to uppercase
#     # Convert the modified string back to a UUID
#     # custom_id = uuid.UUID(modified_uuid_str)
#     # return custom_id
#     return generated_uuid
#
# # Generate a customized UUID
# custom_id = custom_uuid()
#
# # Use the custom_id as needed
# print(custom_id)


# import uuid
# import base64
#
# def short_id():
#     generated_uuid = uuid.uuid4()
#     # Convert the UUID to bytes
#     uuid_bytes = generated_uuid.bytes
#     # Encode the bytes using Base64
#     encoded_id = base64.urlsafe_b64encode(uuid_bytes).rstrip(b'=')
#     return encoded_id.decode('utf-8')
#
# # Generate a shorter ID
# shortened_id = short_id()
#
# # Use the shortened_id as needed
# print(shortened_id)


# class IDGenerator:
#     def __init__(self):
#         self.counter = 0
#
#     def generate_id(self):
#         self.counter += 1
#         return self.counter
#
# # Create an instance of the IDGenerator
# id_generator = IDGenerator()
#
# # Generate a shorter numeric ID
# short_numeric_id = id_generator.generate_id()
# print(short_numeric_id)

# import uuid
#
# def shorten_uuid():
#     generated_uuid = uuid.uuid1(node=4578, clock_seq=98745641)
#     # Get the integer value from the UUID
#     int_value = int(generated_uuid)
#     return int_value
#
# # Generate a shorter numeric ID from a UUID
# shortened_id = shorten_uuid()
# print(shortened_id)



