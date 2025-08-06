import jinja2

from teams_webhook import send_teams_message_via_webhook


TEAMS_WEBHOOK_URL = "https://prod-08.australiaeast.logic.azure.com:443/......"

def create_notification_message(deleted_images: list) -> str:
    
    context = {
        "deleted_images": deleted_images,
        "acr_name": "myacr",
        "link_to_pipeline": "http://localhost/"
    }
    
    with open("clean_up_message.j2", "r") as template_file:
        template_content = template_file.read()
    template = jinja2.Template(template_content)
    return template.render(**context)

if __name__ == "__main__":

    deleted_images = ["image1",
                      "verylongimagename_exampleverylongimagename_exampleverylongimagename_example",
                      "image3"]

    print("=== Testing Teams Webhook ===")
 
    message = create_notification_message(deleted_images)

    send_teams_message_via_webhook(message, TEAMS_WEBHOOK_URL)
