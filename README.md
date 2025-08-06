# Teams Webhook Integration

This repository contains a Python function to send messages to Microsoft Teams channels via webhook.

## Webhook URL

To generate a webhook URL and set up a workflow in Teams, follow these steps:

1. In Teams, open Workflows app
2. Create a new workflow - "Send a webhook alerts to a chat" or "Send a webhook alerts to a channel"
3. Copy the generated webhook URL
4. Use the folowing code to extract messages from the webhook payload:

```

@triggerBody()?['text']
@triggerBody()?['subject']
```