import ollama, json
from mcp_server import DEVICES
# Explicit allowlist: model output is data, never Python or shell code.
messages = [{'role':'system','content':'Answer network inventory questions. Use get_device for facts.'}]
get_device_schema = {'type':'function','function':{'name':'get_device','description':'Read device inventory','parameters':{'type':'object','properties':{'hostname':{'type':'string','enum':list(DEVICES)}},'required':['hostname']}}}
while True:
    q=input('Question (quit to stop): ')
    if q=='quit': break
    messages.append({'role':'user','content':q})
    for _ in range(4):
        response=ollama.chat(model='qwen2.5:3b',messages=messages,tools=[get_device_schema])
        messages.append(response.message)
        if not response.message.tool_calls:
            print(response.message.content); break
        for call in response.message.tool_calls:
            args=call.function.arguments
            result=DEVICES.get(args.get('hostname'),{'error':'unknown device'}) if call.function.name=='get_device' else {'error':'denied'}
            messages.append({'role':'tool','tool_name':call.function.name,'content':json.dumps(result)})
