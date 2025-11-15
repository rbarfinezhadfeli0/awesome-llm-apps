# service.py - Keywords

**File:** `advanced_ai_agents/single_agent_apps/windows_use_autonomous_agent/windows_use/agent/tools/service.py`

**Total Keywords:** 315


## A

### `actions`
- **Occurrences:** 2
- **Context:** `'Move mouse cursor to specific coordinates without clicking. Useful for hovering over elements or po...`
- **See:** [service.py docs](./service_docs.md)

### `adding`
- **Occurrences:** 1
- **Context:** `'Pause execution for specified duration in seconds. Useful for waiting for applications to load, ani...`
- **See:** [service.py docs](./service_docs.md)

### `agent`
- **Occurrences:** 1
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `alt`
- **Occurrences:** 1
- **Context:** `'Execute keyboard shortcuts using key combinations. Pass keys as list (e.g., ["ctrl", "c"] for copy,...`
- **See:** [service.py docs](./service_docs.md)

### `amount`
- **Occurrences:** 1
- **Context:** `'Scroll at specific coordinates or current mouse position. Use wheel_times to control scroll amount ...`
- **See:** [service.py docs](./service_docs.md)

### `analysis`
- **Occurrences:** 1
- **Context:** `'Fetch and convert webpage content to markdown format. Provide full URL including protocol (http/htt...`
- **See:** [service.py docs](./service_docs.md)

### `animations`
- **Occurrences:** 1
- **Context:** `'Pause execution for specified duration in seconds. Useful for waiting for applications to load, ani...`
- **See:** [service.py docs](./service_docs.md)

### `answer`
- **Occurrences:** 2
- **Context:** `def done_tool(answer:str,desktop:Desktop=None):`
- **See:** [service.py docs](./service_docs.md)

### `app`
- **Occurrences:** 1
- **Context:** `'Execute keyboard shortcuts using key combinations. Pass keys as list (e.g., ["ctrl", "c"] for copy,...`
- **See:** [service.py docs](./service_docs.md)

### `append`
- **Occurrences:** 1
- **Context:** `'Type text into input fields, text areas, or focused elements. Set clear=True to replace existing te...`
- **See:** [service.py docs](./service_docs.md)

### `application`
- **Occurrences:** 1
- **Context:** `'Launch an application present in start menu (e.g., "notepad", "calculator", "chrome")'`
- **See:** [service.py docs](./service_docs.md)

### `applications`
- **Occurrences:** 1
- **Context:** `'Pause execution for specified duration in seconds. Useful for waiting for applications to load, ani...`
- **See:** [service.py docs](./service_docs.md)

### `areas`
- **Occurrences:** 1
- **Context:** `'Type text into input fields, text areas, or focused elements. Set clear=True to replace existing te...`
- **See:** [service.py docs](./service_docs.md)

### `args_schema`
- **Occurrences:** 13
- **Context:** `@tool('Done Tool',args_schema=Done)`
- **See:** [service.py docs](./service_docs.md)

### `arrow`
- **Occurrences:** 1
- **Context:** `'Press individual keyboard keys. Supports special keys like "enter", "escape", "tab", "space", "back...`
- **See:** [service.py docs](./service_docs.md)


## B

### `backspace`
- **Occurrences:** 2
- **Context:** `pg.press('backspace')`
- **See:** [service.py docs](./service_docs.md)

### `before`
- **Occurrences:** 1
- **Context:** `'Move mouse cursor to specific coordinates without clicking. Useful for hovering over elements or po...`
- **See:** [service.py docs](./service_docs.md)

### `between`
- **Occurrences:** 1
- **Context:** `'Pause execution for specified duration in seconds. Useful for waiting for applications to load, ani...`
- **See:** [service.py docs](./service_docs.md)

### `button`
- **Occurrences:** 4
- **Context:** `def click_tool(loc:tuple[int,int],button:Literal['left','right','middle']='left',clicks:int=1,deskto...`
- **See:** [service.py docs](./service_docs.md)

### `buttons`
- **Occurrences:** 1
- **Context:** `'Click on UI elements at specific coordinates. Supports left/right/middle mouse buttons and single/d...`
- **See:** [service.py docs](./service_docs.md)


## C

### `Click`
- **Occurrences:** 6
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `Clicked`
- **Occurrences:** 1
- **Context:** `return f'{num_clicks.get(clicks)} {button} Clicked on {control.Name} Element with ControlType {contr...`
- **See:** [service.py docs](./service_docs.md)

### `Clipboard`
- **Occurrences:** 9
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `Code`
- **Occurrences:** 2
- **Context:** `'Execute PowerShell commands and return the output with status code'`
- **See:** [service.py docs](./service_docs.md)

### `Content`
- **Occurrences:** 7
- **Context:** `'Copy text to clipboard or retrieve current clipboard content. Use "copy" mode with text parameter t...`
- **See:** [service.py docs](./service_docs.md)

### `ControlType`
- **Occurrences:** 3
- **Context:** `return f'{num_clicks.get(clicks)} {button} Clicked on {control.Name} Element with ControlType {contr...`
- **See:** [service.py docs](./service_docs.md)

### `ControlTypeName`
- **Occurrences:** 3
- **Context:** `return f'{num_clicks.get(clicks)} {button} Clicked on {control.Name} Element with ControlType {contr...`
- **See:** [service.py docs](./service_docs.md)

### `Copied`
- **Occurrences:** 1
- **Context:** `return f'Copied "{text}" to clipboard'`
- **See:** [service.py docs](./service_docs.md)

### `Copy`
- **Occurrences:** 10
- **Context:** `def clipboard_tool(mode: Literal['copy', 'paste'], text: str = None,desktop:Desktop=None)->str:`
- **See:** [service.py docs](./service_docs.md)

### `calculator`
- **Occurrences:** 1
- **Context:** `'Launch an application present in start menu (e.g., "notepad", "calculator", "chrome")'`
- **See:** [service.py docs](./service_docs.md)

### `caret_position`
- **Occurrences:** 3
- **Context:** `def type_tool(loc:tuple[int,int],text:str,clear:str='false',caret_position:Literal['start','idle','e...`
- **See:** [service.py docs](./service_docs.md)

### `case`
- **Occurrences:** 9
- **Context:** `case 'vertical':`
- **See:** [service.py docs](./service_docs.md)

### `chrome`
- **Occurrences:** 1
- **Context:** `'Launch an application present in start menu (e.g., "notepad", "calculator", "chrome")'`
- **See:** [service.py docs](./service_docs.md)

### `clear`
- **Occurrences:** 3
- **Context:** `def type_tool(loc:tuple[int,int],text:str,clear:str='false',caret_position:Literal['start','idle','e...`
- **See:** [service.py docs](./service_docs.md)

### `click`
- **Occurrences:** 6
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `click_on`
- **Occurrences:** 1
- **Context:** `cursor.click_on(loc)`
- **See:** [service.py docs](./service_docs.md)

### `click_tool`
- **Occurrences:** 1
- **Context:** `def click_tool(loc:tuple[int,int],button:Literal['left','right','middle']='left',clicks:int=1,deskto...`
- **See:** [service.py docs](./service_docs.md)

### `clicked`
- **Occurrences:** 1
- **Context:** `return f'{num_clicks.get(clicks)} {button} Clicked on {control.Name} Element with ControlType {contr...`
- **See:** [service.py docs](./service_docs.md)

### `clicking`
- **Occurrences:** 1
- **Context:** `'Move mouse cursor to specific coordinates without clicking. Useful for hovering over elements or po...`
- **See:** [service.py docs](./service_docs.md)

### `clicks`
- **Occurrences:** 5
- **Context:** `def click_tool(loc:tuple[int,int],button:Literal['left','right','middle']='left',clicks:int=1,deskto...`
- **See:** [service.py docs](./service_docs.md)

### `clipboard`
- **Occurrences:** 9
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `clipboard_content`
- **Occurrences:** 2
- **Context:** `clipboard_content = pc.paste()  # Get text from system clipboard`
- **See:** [service.py docs](./service_docs.md)

### `clipboard_tool`
- **Occurrences:** 1
- **Context:** `def clipboard_tool(mode: Literal['copy', 'paste'], text: str = None,desktop:Desktop=None)->str:`
- **See:** [service.py docs](./service_docs.md)

### `code`
- **Occurrences:** 2
- **Context:** `'Execute PowerShell commands and return the output with status code'`
- **See:** [service.py docs](./service_docs.md)

### `combinations`
- **Occurrences:** 1
- **Context:** `'Execute keyboard shortcuts using key combinations. Pass keys as list (e.g., ["ctrl", "c"] for copy,...`
- **See:** [service.py docs](./service_docs.md)

### `command`
- **Occurrences:** 2
- **Context:** `def shell_tool(command: str,desktop:Desktop=None) -> str:`
- **See:** [service.py docs](./service_docs.md)

### `commands`
- **Occurrences:** 1
- **Context:** `'Execute PowerShell commands and return the output with status code'`
- **See:** [service.py docs](./service_docs.md)

### `complete`
- **Occurrences:** 1
- **Context:** `'Pause execution for specified duration in seconds. Useful for waiting for applications to load, ani...`
- **See:** [service.py docs](./service_docs.md)

### `completed`
- **Occurrences:** 1
- **Context:** `'''To indicate that the task is completed'''`
- **See:** [service.py docs](./service_docs.md)

### `content`
- **Occurrences:** 7
- **Context:** `'Copy text to clipboard or retrieve current clipboard content. Use "copy" mode with text parameter t...`
- **See:** [service.py docs](./service_docs.md)

### `contents`
- **Occurrences:** 1
- **Context:** `return f'Scraped the contents of the entire webpage:\n{content}'`
- **See:** [service.py docs](./service_docs.md)

### `control`
- **Occurrences:** 10
- **Context:** `control=desktop.get_element_under_cursor()`
- **See:** [service.py docs](./service_docs.md)

### `controltype`
- **Occurrences:** 3
- **Context:** `return f'{num_clicks.get(clicks)} {button} Clicked on {control.Name} Element with ControlType {contr...`
- **See:** [service.py docs](./service_docs.md)

### `controltypename`
- **Occurrences:** 3
- **Context:** `return f'{num_clicks.get(clicks)} {button} Clicked on {control.Name} Element with ControlType {contr...`
- **See:** [service.py docs](./service_docs.md)

### `convert`
- **Occurrences:** 1
- **Context:** `'Fetch and convert webpage content to markdown format. Provide full URL including protocol (http/htt...`
- **See:** [service.py docs](./service_docs.md)

### `coordinates`
- **Occurrences:** 7
- **Context:** `'Click on UI elements at specific coordinates. Supports left/right/middle mouse buttons and single/d...`
- **See:** [service.py docs](./service_docs.md)

### `copied`
- **Occurrences:** 1
- **Context:** `return f'Copied "{text}" to clipboard'`
- **See:** [service.py docs](./service_docs.md)

### `copy`
- **Occurrences:** 10
- **Context:** `def clipboard_tool(mode: Literal['copy', 'paste'], text: str = None,desktop:Desktop=None)->str:`
- **See:** [service.py docs](./service_docs.md)

### `ctrl`
- **Occurrences:** 2
- **Context:** `pg.hotkey('ctrl','a')`
- **See:** [service.py docs](./service_docs.md)

### `current`
- **Occurrences:** 2
- **Context:** `'Copy text to clipboard or retrieve current clipboard content. Use "copy" mode with text parameter t...`
- **See:** [service.py docs](./service_docs.md)

### `cursor`
- **Occurrences:** 8
- **Context:** `cursor=SystemCursor()`
- **See:** [service.py docs](./service_docs.md)


## D

### `Desktop`
- **Occurrences:** 33
- **Context:** `from windows_use.desktop import Desktop`
- **See:** [service.py docs](./service_docs.md)

### `Done`
- **Occurrences:** 3
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `Double`
- **Occurrences:** 2
- **Context:** `'Click on UI elements at specific coordinates. Supports left/right/middle mouse buttons and single/d...`
- **See:** [service.py docs](./service_docs.md)

### `Drag`
- **Occurrences:** 5
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `Dragged`
- **Occurrences:** 1
- **Context:** `return f'Dragged the {control.Name} element with ControlType {control.ControlTypeName} from ({x1},{y...`
- **See:** [service.py docs](./service_docs.md)

### `def`
- **Occurrences:** 13
- **Context:** `def done_tool(answer:str,desktop:Desktop=None):`
- **See:** [service.py docs](./service_docs.md)

### `delays`
- **Occurrences:** 1
- **Context:** `'Pause execution for specified duration in seconds. Useful for waiting for applications to load, ani...`
- **See:** [service.py docs](./service_docs.md)

### `delete`
- **Occurrences:** 1
- **Context:** `'Press individual keyboard keys. Supports special keys like "enter", "escape", "tab", "space", "back...`
- **See:** [service.py docs](./service_docs.md)

### `desktop`
- **Occurrences:** 33
- **Context:** `from windows_use.desktop import Desktop`
- **See:** [service.py docs](./service_docs.md)

### `destination`
- **Occurrences:** 1
- **Context:** `'Drag and drop operation from source coordinates to destination coordinates. Useful for moving files...`
- **See:** [service.py docs](./service_docs.md)

### `dialog`
- **Occurrences:** 1
- **Context:** `'Execute keyboard shortcuts using key combinations. Pass keys as list (e.g., ["ctrl", "c"] for copy,...`
- **See:** [service.py docs](./service_docs.md)

### `direction`
- **Occurrences:** 6
- **Context:** `def scroll_tool(loc:tuple[int,int]=None,type:Literal['horizontal','vertical']='vertical',direction:L...`
- **See:** [service.py docs](./service_docs.md)

### `done`
- **Occurrences:** 3
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `done_tool`
- **Occurrences:** 1
- **Context:** `def done_tool(answer:str,desktop:Desktop=None):`
- **See:** [service.py docs](./service_docs.md)

### `double`
- **Occurrences:** 2
- **Context:** `'Click on UI elements at specific coordinates. Supports left/right/middle mouse buttons and single/d...`
- **See:** [service.py docs](./service_docs.md)

### `down`
- **Occurrences:** 5
- **Context:** `def scroll_tool(loc:tuple[int,int]=None,type:Literal['horizontal','vertical']='vertical',direction:L...`
- **See:** [service.py docs](./service_docs.md)

### `drag`
- **Occurrences:** 5
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `drag_and_drop`
- **Occurrences:** 1
- **Context:** `cursor.drag_and_drop(from_loc,to_loc)`
- **See:** [service.py docs](./service_docs.md)

### `drag_tool`
- **Occurrences:** 1
- **Context:** `def drag_tool(from_loc:tuple[int,int],to_loc:tuple[int,int],desktop:Desktop=None)->str:`
- **See:** [service.py docs](./service_docs.md)

### `dragged`
- **Occurrences:** 1
- **Context:** `return f'Dragged the {control.Name} element with ControlType {control.ControlTypeName} from ({x1},{y...`
- **See:** [service.py docs](./service_docs.md)

### `drop`
- **Occurrences:** 2
- **Context:** `'Drag and drop operation from source coordinates to destination coordinates. Useful for moving files...`
- **See:** [service.py docs](./service_docs.md)

### `duration`
- **Occurrences:** 4
- **Context:** `def wait_tool(duration:int,desktop:Desktop=None)->str:`
- **See:** [service.py docs](./service_docs.md)


## E

### `Element`
- **Occurrences:** 4
- **Context:** `return f'{num_clicks.get(clicks)} {button} Clicked on {control.Name} Element with ControlType {contr...`
- **See:** [service.py docs](./service_docs.md)

### `Essential`
- **Occurrences:** 1
- **Context:** `'Scroll at specific coordinates or current mouse position. Use wheel_times to control scroll amount ...`
- **See:** [service.py docs](./service_docs.md)

### `Execute`
- **Occurrences:** 2
- **Context:** `'Execute PowerShell commands and return the output with status code'`
- **See:** [service.py docs](./service_docs.md)

### `element`
- **Occurrences:** 4
- **Context:** `return f'{num_clicks.get(clicks)} {button} Clicked on {control.Name} Element with ControlType {contr...`
- **See:** [service.py docs](./service_docs.md)

### `elements`
- **Occurrences:** 3
- **Context:** `'Click on UI elements at specific coordinates. Supports left/right/middle mouse buttons and single/d...`
- **See:** [service.py docs](./service_docs.md)

### `elif`
- **Occurrences:** 2
- **Context:** `elif mode == 'paste':`
- **See:** [service.py docs](./service_docs.md)

### `end`
- **Occurrences:** 3
- **Context:** `def type_tool(loc:tuple[int,int],text:str,clear:str='false',caret_position:Literal['start','idle','e...`
- **See:** [service.py docs](./service_docs.md)

### `enter`
- **Occurrences:** 1
- **Context:** `'Press individual keyboard keys. Supports special keys like "enter", "escape", "tab", "space", "back...`
- **See:** [service.py docs](./service_docs.md)

### `entire`
- **Occurrences:** 1
- **Context:** `return f'Scraped the contents of the entire webpage:\n{content}'`
- **See:** [service.py docs](./service_docs.md)

### `escape`
- **Occurrences:** 1
- **Context:** `'Press individual keyboard keys. Supports special keys like "enter", "escape", "tab", "space", "back...`
- **See:** [service.py docs](./service_docs.md)

### `essential`
- **Occurrences:** 1
- **Context:** `'Scroll at specific coordinates or current mouse position. Use wheel_times to control scroll amount ...`
- **See:** [service.py docs](./service_docs.md)

### `execute`
- **Occurrences:** 2
- **Context:** `'Execute PowerShell commands and return the output with status code'`
- **See:** [service.py docs](./service_docs.md)

### `execute_command`
- **Occurrences:** 1
- **Context:** `response,status=desktop.execute_command(command)`
- **See:** [service.py docs](./service_docs.md)

### `execution`
- **Occurrences:** 1
- **Context:** `'Pause execution for specified duration in seconds. Useful for waiting for applications to load, ani...`
- **See:** [service.py docs](./service_docs.md)

### `existing`
- **Occurrences:** 1
- **Context:** `'Type text into input fields, text areas, or focused elements. Set clear=True to replace existing te...`
- **See:** [service.py docs](./service_docs.md)


## F

### `Failed`
- **Occurrences:** 1
- **Context:** `return f'Failed to launch {name.title()}.'`
- **See:** [service.py docs](./service_docs.md)

### `Fetch`
- **Occurrences:** 1
- **Context:** `'Fetch and convert webpage content to markdown format. Provide full URL including protocol (http/htt...`
- **See:** [service.py docs](./service_docs.md)

### `f12`
- **Occurrences:** 1
- **Context:** `'Press individual keyboard keys. Supports special keys like "enter", "escape", "tab", "space", "back...`
- **See:** [service.py docs](./service_docs.md)

### `failed`
- **Occurrences:** 1
- **Context:** `return f'Failed to launch {name.title()}.'`
- **See:** [service.py docs](./service_docs.md)

### `fetch`
- **Occurrences:** 1
- **Context:** `'Fetch and convert webpage content to markdown format. Provide full URL including protocol (http/htt...`
- **See:** [service.py docs](./service_docs.md)

### `fields`
- **Occurrences:** 1
- **Context:** `'Type text into input fields, text areas, or focused elements. Set clear=True to replace existing te...`
- **See:** [service.py docs](./service_docs.md)

### `files`
- **Occurrences:** 1
- **Context:** `'Drag and drop operation from source coordinates to destination coordinates. Useful for moving files...`
- **See:** [service.py docs](./service_docs.md)

### `first`
- **Occurrences:** 1
- **Context:** `'Type text into input fields, text areas, or focused elements. Set clear=True to replace existing te...`
- **See:** [service.py docs](./service_docs.md)

### `focused`
- **Occurrences:** 1
- **Context:** `'Type text into input fields, text areas, or focused elements. Set clear=True to replace existing te...`
- **See:** [service.py docs](./service_docs.md)

### `format`
- **Occurrences:** 1
- **Context:** `'Fetch and convert webpage content to markdown format. Provide full URL including protocol (http/htt...`
- **See:** [service.py docs](./service_docs.md)

### `from_loc`
- **Occurrences:** 3
- **Context:** `def drag_tool(from_loc:tuple[int,int],to_loc:tuple[int,int],desktop:Desktop=None)->str:`
- **See:** [service.py docs](./service_docs.md)

### `full`
- **Occurrences:** 1
- **Context:** `'Fetch and convert webpage content to markdown format. Provide full URL including protocol (http/htt...`
- **See:** [service.py docs](./service_docs.md)

### `function`
- **Occurrences:** 1
- **Context:** `'Press individual keyboard keys. Supports special keys like "enter", "escape", "tab", "space", "back...`
- **See:** [service.py docs](./service_docs.md)


## G

### `Get`
- **Occurrences:** 3
- **Context:** `clipboard_content = pc.paste()  # Get text from system clipboard`
- **See:** [service.py docs](./service_docs.md)

### `get`
- **Occurrences:** 3
- **Context:** `clipboard_content = pc.paste()  # Get text from system clipboard`
- **See:** [service.py docs](./service_docs.md)

### `get_element_under_cursor`
- **Occurrences:** 3
- **Context:** `control=desktop.get_element_under_cursor()`
- **See:** [service.py docs](./service_docs.md)


## H

### `home`
- **Occurrences:** 1
- **Context:** `pg.press('home')`
- **See:** [service.py docs](./service_docs.md)

### `horizontal`
- **Occurrences:** 3
- **Context:** `def scroll_tool(loc:tuple[int,int]=None,type:Literal['horizontal','vertical']='vertical',direction:L...`
- **See:** [service.py docs](./service_docs.md)

### `hotkey`
- **Occurrences:** 2
- **Context:** `pg.hotkey('ctrl','a')`
- **See:** [service.py docs](./service_docs.md)

### `hovering`
- **Occurrences:** 1
- **Context:** `'Move mouse cursor to specific coordinates without clicking. Useful for hovering over elements or po...`
- **See:** [service.py docs](./service_docs.md)

### `html`
- **Occurrences:** 3
- **Context:** `html=response.text`
- **See:** [service.py docs](./service_docs.md)

### `http`
- **Occurrences:** 1
- **Context:** `'Fetch and convert webpage content to markdown format. Provide full URL including protocol (http/htt...`
- **See:** [service.py docs](./service_docs.md)

### `https`
- **Occurrences:** 1
- **Context:** `'Fetch and convert webpage content to markdown format. Provide full URL including protocol (http/htt...`
- **See:** [service.py docs](./service_docs.md)

### `humancursor`
- **Occurrences:** 1
- **Context:** `from humancursor import SystemCursor`
- **See:** [service.py docs](./service_docs.md)


## I

### `Invalid`
- **Occurrences:** 4
- **Context:** `raise ValueError('Invalid mode. Use "copy" or "paste".')`
- **See:** [service.py docs](./service_docs.md)

### `idle`
- **Occurrences:** 2
- **Context:** `def type_tool(loc:tuple[int,int],text:str,clear:str='false',caret_position:Literal['start','idle','e...`
- **See:** [service.py docs](./service_docs.md)

### `including`
- **Occurrences:** 1
- **Context:** `'Fetch and convert webpage content to markdown format. Provide full URL including protocol (http/htt...`
- **See:** [service.py docs](./service_docs.md)

### `indicate`
- **Occurrences:** 1
- **Context:** `'''To indicate that the task is completed'''`
- **See:** [service.py docs](./service_docs.md)

### `individual`
- **Occurrences:** 1
- **Context:** `'Press individual keyboard keys. Supports special keys like "enter", "escape", "tab", "space", "back...`
- **See:** [service.py docs](./service_docs.md)

### `input`
- **Occurrences:** 1
- **Context:** `'Type text into input fields, text areas, or focused elements. Set clear=True to replace existing te...`
- **See:** [service.py docs](./service_docs.md)

### `int`
- **Occurrences:** 15
- **Context:** `def click_tool(loc:tuple[int,int],button:Literal['left','right','middle']='left',clicks:int=1,deskto...`
- **See:** [service.py docs](./service_docs.md)

### `interactions`
- **Occurrences:** 1
- **Context:** `'Drag and drop operation from source coordinates to destination coordinates. Useful for moving files...`
- **See:** [service.py docs](./service_docs.md)

### `interval`
- **Occurrences:** 1
- **Context:** `pg.typewrite(text,interval=0.1)`
- **See:** [service.py docs](./service_docs.md)

### `into`
- **Occurrences:** 1
- **Context:** `'Type text into input fields, text areas, or focused elements. Set clear=True to replace existing te...`
- **See:** [service.py docs](./service_docs.md)

### `invalid`
- **Occurrences:** 4
- **Context:** `raise ValueError('Invalid mode. Use "copy" or "paste".')`
- **See:** [service.py docs](./service_docs.md)


## J

### `join`
- **Occurrences:** 1
- **Context:** `return f'Pressed {'+'.join(shortcut)}.'`
- **See:** [service.py docs](./service_docs.md)


## K

### `Key`
- **Occurrences:** 8
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `key`
- **Occurrences:** 8
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `key_tool`
- **Occurrences:** 1
- **Context:** `def key_tool(key:str='',desktop:Desktop=None)->str:`
- **See:** [service.py docs](./service_docs.md)

### `keyboard`
- **Occurrences:** 2
- **Context:** `'Execute keyboard shortcuts using key combinations. Pass keys as list (e.g., ["ctrl", "c"] for copy,...`
- **See:** [service.py docs](./service_docs.md)

### `keydown`
- **Occurrences:** 2
- **Context:** `pg.keyDown('Shift')`
- **See:** [service.py docs](./service_docs.md)

### `keys`
- **Occurrences:** 5
- **Context:** `'Execute keyboard shortcuts using key combinations. Pass keys as list (e.g., ["ctrl", "c"] for copy,...`
- **See:** [service.py docs](./service_docs.md)

### `keyup`
- **Occurrences:** 2
- **Context:** `pg.keyUp('Shift')`
- **See:** [service.py docs](./service_docs.md)


## L

### `Launch`
- **Occurrences:** 5
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `Launched`
- **Occurrences:** 1
- **Context:** `return f'Launched {name.title()}.'`
- **See:** [service.py docs](./service_docs.md)

### `Literal`
- **Occurrences:** 6
- **Context:** `from typing import Literal`
- **See:** [service.py docs](./service_docs.md)

### `langchain`
- **Occurrences:** 1
- **Context:** `from langchain.tools import tool`
- **See:** [service.py docs](./service_docs.md)

### `langchain.tools`
- **Occurrences:** 1
- **Context:** `from langchain.tools import tool`
- **See:** [service.py docs](./service_docs.md)

### `launch`
- **Occurrences:** 5
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `launch_app`
- **Occurrences:** 1
- **Context:** `_,status=desktop.launch_app(name)`
- **See:** [service.py docs](./service_docs.md)

### `launch_tool`
- **Occurrences:** 1
- **Context:** `def launch_tool(name: str,desktop:Desktop=None) -> str:`
- **See:** [service.py docs](./service_docs.md)

### `launched`
- **Occurrences:** 1
- **Context:** `return f'Launched {name.title()}.'`
- **See:** [service.py docs](./service_docs.md)

### `left`
- **Occurrences:** 7
- **Context:** `def click_tool(loc:tuple[int,int],button:Literal['left','right','middle']='left',clicks:int=1,deskto...`
- **See:** [service.py docs](./service_docs.md)

### `like`
- **Occurrences:** 1
- **Context:** `'Press individual keyboard keys. Supports special keys like "enter", "escape", "tab", "space", "back...`
- **See:** [service.py docs](./service_docs.md)

### `lines`
- **Occurrences:** 1
- **Context:** `'Scroll at specific coordinates or current mouse position. Use wheel_times to control scroll amount ...`
- **See:** [service.py docs](./service_docs.md)

### `list`
- **Occurrences:** 2
- **Context:** `def shortcut_tool(shortcut:list[str],desktop:Desktop=None):`
- **See:** [service.py docs](./service_docs.md)

### `lists`
- **Occurrences:** 1
- **Context:** `'Scroll at specific coordinates or current mouse position. Use wheel_times to control scroll amount ...`
- **See:** [service.py docs](./service_docs.md)

### `literal`
- **Occurrences:** 6
- **Context:** `from typing import Literal`
- **See:** [service.py docs](./service_docs.md)

### `load`
- **Occurrences:** 1
- **Context:** `'Pause execution for specified duration in seconds. Useful for waiting for applications to load, ani...`
- **See:** [service.py docs](./service_docs.md)

### `loc`
- **Occurrences:** 9
- **Context:** `def click_tool(loc:tuple[int,int],button:Literal['left','right','middle']='left',clicks:int=1,deskto...`
- **See:** [service.py docs](./service_docs.md)

### `long`
- **Occurrences:** 1
- **Context:** `'Scroll at specific coordinates or current mouse position. Use wheel_times to control scroll amount ...`
- **See:** [service.py docs](./service_docs.md)


## M

### `Move`
- **Occurrences:** 4
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `Moved`
- **Occurrences:** 1
- **Context:** `return f'Moved the mouse pointer to ({x},{y}).'`
- **See:** [service.py docs](./service_docs.md)

### `markdown`
- **Occurrences:** 1
- **Context:** `'Fetch and convert webpage content to markdown format. Provide full URL including protocol (http/htt...`
- **See:** [service.py docs](./service_docs.md)

### `markdownify`
- **Occurrences:** 3
- **Context:** `from markdownify import markdownify`
- **See:** [service.py docs](./service_docs.md)

### `match`
- **Occurrences:** 3
- **Context:** `match type:`
- **See:** [service.py docs](./service_docs.md)

### `menu`
- **Occurrences:** 1
- **Context:** `'Launch an application present in start menu (e.g., "notepad", "calculator", "chrome")'`
- **See:** [service.py docs](./service_docs.md)

### `middle`
- **Occurrences:** 2
- **Context:** `def click_tool(loc:tuple[int,int],button:Literal['left','right','middle']='left',clicks:int=1,deskto...`
- **See:** [service.py docs](./service_docs.md)

### `mode`
- **Occurrences:** 6
- **Context:** `def clipboard_tool(mode: Literal['copy', 'paste'], text: str = None,desktop:Desktop=None)->str:`
- **See:** [service.py docs](./service_docs.md)

### `mouse`
- **Occurrences:** 4
- **Context:** `'Click on UI elements at specific coordinates. Supports left/right/middle mouse buttons and single/d...`
- **See:** [service.py docs](./service_docs.md)

### `move`
- **Occurrences:** 4
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `move_to`
- **Occurrences:** 3
- **Context:** `cursor.move_to(loc)`
- **See:** [service.py docs](./service_docs.md)

### `move_tool`
- **Occurrences:** 1
- **Context:** `def move_tool(to_loc:tuple[int,int],desktop:Desktop=None)->str:`
- **See:** [service.py docs](./service_docs.md)

### `moved`
- **Occurrences:** 1
- **Context:** `return f'Moved the mouse pointer to ({x},{y}).'`
- **See:** [service.py docs](./service_docs.md)

### `moving`
- **Occurrences:** 1
- **Context:** `'Drag and drop operation from source coordinates to destination coordinates. Useful for moving files...`
- **See:** [service.py docs](./service_docs.md)


## N

### `Name`
- **Occurrences:** 7
- **Context:** `def launch_tool(name: str,desktop:Desktop=None) -> str:`
- **See:** [service.py docs](./service_docs.md)

### `name`
- **Occurrences:** 7
- **Context:** `def launch_tool(name: str,desktop:Desktop=None) -> str:`
- **See:** [service.py docs](./service_docs.md)

### `navigating`
- **Occurrences:** 1
- **Context:** `'Scroll at specific coordinates or current mouse position. Use wheel_times to control scroll amount ...`
- **See:** [service.py docs](./service_docs.md)

### `notepad`
- **Occurrences:** 1
- **Context:** `'Launch an application present in start menu (e.g., "notepad", "calculator", "chrome")'`
- **See:** [service.py docs](./service_docs.md)

### `nresponse`
- **Occurrences:** 1
- **Context:** `return f'Status Code: {status}\nResponse: {response}'`
- **See:** [service.py docs](./service_docs.md)

### `num_clicks`
- **Occurrences:** 2
- **Context:** `num_clicks={1:'Single',2:'Double',3:'Triple'}`
- **See:** [service.py docs](./service_docs.md)


## O

### `operation`
- **Occurrences:** 1
- **Context:** `'Drag and drop operation from source coordinates to destination coordinates. Useful for moving files...`
- **See:** [service.py docs](./service_docs.md)

### `other`
- **Occurrences:** 1
- **Context:** `'Move mouse cursor to specific coordinates without clicking. Useful for hovering over elements or po...`
- **See:** [service.py docs](./service_docs.md)

### `output`
- **Occurrences:** 2
- **Context:** `'Execute PowerShell commands and return the output with status code'`
- **See:** [service.py docs](./service_docs.md)

### `over`
- **Occurrences:** 1
- **Context:** `'Move mouse cursor to specific coordinates without clicking. Useful for hovering over elements or po...`
- **See:** [service.py docs](./service_docs.md)


## P

### `Pass`
- **Occurrences:** 2
- **Context:** `pass`
- **See:** [service.py docs](./service_docs.md)

### `Pause`
- **Occurrences:** 1
- **Context:** `'Pause execution for specified duration in seconds. Useful for waiting for applications to load, ani...`
- **See:** [service.py docs](./service_docs.md)

### `PowerShell`
- **Occurrences:** 1
- **Context:** `'Execute PowerShell commands and return the output with status code'`
- **See:** [service.py docs](./service_docs.md)

### `Press`
- **Occurrences:** 5
- **Context:** `pg.press('home')`
- **See:** [service.py docs](./service_docs.md)

### `Pressed`
- **Occurrences:** 2
- **Context:** `return f'Pressed {'+'.join(shortcut)}.'`
- **See:** [service.py docs](./service_docs.md)

### `Provide`
- **Occurrences:** 1
- **Context:** `'Fetch and convert webpage content to markdown format. Provide full URL including protocol (http/htt...`
- **See:** [service.py docs](./service_docs.md)

### `pages`
- **Occurrences:** 1
- **Context:** `'Scroll at specific coordinates or current mouse position. Use wheel_times to control scroll amount ...`
- **See:** [service.py docs](./service_docs.md)

### `parameter`
- **Occurrences:** 1
- **Context:** `'Copy text to clipboard or retrieve current clipboard content. Use "copy" mode with text parameter t...`
- **See:** [service.py docs](./service_docs.md)

### `pass`
- **Occurrences:** 2
- **Context:** `pass`
- **See:** [service.py docs](./service_docs.md)

### `paste`
- **Occurrences:** 5
- **Context:** `def clipboard_tool(mode: Literal['copy', 'paste'], text: str = None,desktop:Desktop=None)->str:`
- **See:** [service.py docs](./service_docs.md)

### `pause`
- **Occurrences:** 1
- **Context:** `'Pause execution for specified duration in seconds. Useful for waiting for applications to load, ani...`
- **See:** [service.py docs](./service_docs.md)

### `pointer`
- **Occurrences:** 1
- **Context:** `return f'Moved the mouse pointer to ({x},{y}).'`
- **See:** [service.py docs](./service_docs.md)

### `position`
- **Occurrences:** 1
- **Context:** `'Scroll at specific coordinates or current mouse position. Use wheel_times to control scroll amount ...`
- **See:** [service.py docs](./service_docs.md)

### `positioning`
- **Occurrences:** 1
- **Context:** `'Move mouse cursor to specific coordinates without clicking. Useful for hovering over elements or po...`
- **See:** [service.py docs](./service_docs.md)

### `powershell`
- **Occurrences:** 1
- **Context:** `'Execute PowerShell commands and return the output with status code'`
- **See:** [service.py docs](./service_docs.md)

### `present`
- **Occurrences:** 1
- **Context:** `'Launch an application present in start menu (e.g., "notepad", "calculator", "chrome")'`
- **See:** [service.py docs](./service_docs.md)

### `press`
- **Occurrences:** 5
- **Context:** `pg.press('home')`
- **See:** [service.py docs](./service_docs.md)

### `pressed`
- **Occurrences:** 2
- **Context:** `return f'Pressed {'+'.join(shortcut)}.'`
- **See:** [service.py docs](./service_docs.md)

### `protocol`
- **Occurrences:** 1
- **Context:** `'Fetch and convert webpage content to markdown format. Provide full URL including protocol (http/htt...`
- **See:** [service.py docs](./service_docs.md)

### `provide`
- **Occurrences:** 1
- **Context:** `'Fetch and convert webpage content to markdown format. Provide full URL including protocol (http/htt...`
- **See:** [service.py docs](./service_docs.md)

### `provided`
- **Occurrences:** 1
- **Context:** `raise ValueError("No text provided to copy")`
- **See:** [service.py docs](./service_docs.md)

### `pyautogui`
- **Occurrences:** 1
- **Context:** `import pyautogui as pg`
- **See:** [service.py docs](./service_docs.md)

### `pyperclip`
- **Occurrences:** 1
- **Context:** `import pyperclip as pc`
- **See:** [service.py docs](./service_docs.md)


## R

### `Returns`
- **Occurrences:** 1
- **Context:** `'Fetch and convert webpage content to markdown format. Provide full URL including protocol (http/htt...`
- **See:** [service.py docs](./service_docs.md)

### `Run`
- **Occurrences:** 1
- **Context:** `'Execute keyboard shortcuts using key combinations. Pass keys as list (e.g., ["ctrl", "c"] for copy,...`
- **See:** [service.py docs](./service_docs.md)

### `raise`
- **Occurrences:** 2
- **Context:** `raise ValueError("No text provided to copy")`
- **See:** [service.py docs](./service_docs.md)

### `replace`
- **Occurrences:** 1
- **Context:** `'Type text into input fields, text areas, or focused elements. Set clear=True to replace existing te...`
- **See:** [service.py docs](./service_docs.md)

### `requests`
- **Occurrences:** 2
- **Context:** `import requests`
- **See:** [service.py docs](./service_docs.md)

### `resizing`
- **Occurrences:** 1
- **Context:** `'Drag and drop operation from source coordinates to destination coordinates. Useful for moving files...`
- **See:** [service.py docs](./service_docs.md)

### `response`
- **Occurrences:** 4
- **Context:** `response,status=desktop.execute_command(command)`
- **See:** [service.py docs](./service_docs.md)

### `retrieve`
- **Occurrences:** 2
- **Context:** `'Copy text to clipboard or retrieve current clipboard content. Use "copy" mode with text parameter t...`
- **See:** [service.py docs](./service_docs.md)

### `returns`
- **Occurrences:** 1
- **Context:** `'Fetch and convert webpage content to markdown format. Provide full URL including protocol (http/htt...`
- **See:** [service.py docs](./service_docs.md)

### `right`
- **Occurrences:** 6
- **Context:** `def click_tool(loc:tuple[int,int],button:Literal['left','right','middle']='left',clicks:int=1,deskto...`
- **See:** [service.py docs](./service_docs.md)

### `run`
- **Occurrences:** 1
- **Context:** `'Execute keyboard shortcuts using key combinations. Pass keys as list (e.g., ["ctrl", "c"] for copy,...`
- **See:** [service.py docs](./service_docs.md)


## S

### `Scrape`
- **Occurrences:** 3
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `Scraped`
- **Occurrences:** 1
- **Context:** `return f'Scraped the contents of the entire webpage:\n{content}'`
- **See:** [service.py docs](./service_docs.md)

### `Scroll`
- **Occurrences:** 5
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `Scrolled`
- **Occurrences:** 1
- **Context:** `return f'Scrolled {type} {direction} by {wheel_times} wheel times.'`
- **See:** [service.py docs](./service_docs.md)

### `Set`
- **Occurrences:** 1
- **Context:** `'Type text into input fields, text areas, or focused elements. Set clear=True to replace existing te...`
- **See:** [service.py docs](./service_docs.md)

### `Shell`
- **Occurrences:** 3
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `Shift`
- **Occurrences:** 4
- **Context:** `pg.keyDown('Shift')`
- **See:** [service.py docs](./service_docs.md)

### `Shortcut`
- **Occurrences:** 6
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `Single`
- **Occurrences:** 2
- **Context:** `'Click on UI elements at specific coordinates. Supports left/right/middle mouse buttons and single/d...`
- **See:** [service.py docs](./service_docs.md)

### `State`
- **Occurrences:** 1
- **Context:** `'Click on UI elements at specific coordinates. Supports left/right/middle mouse buttons and single/d...`
- **See:** [service.py docs](./service_docs.md)

### `Status`
- **Occurrences:** 6
- **Context:** `_,status=desktop.launch_app(name)`
- **See:** [service.py docs](./service_docs.md)

### `Supports`
- **Occurrences:** 2
- **Context:** `'Click on UI elements at specific coordinates. Supports left/right/middle mouse buttons and single/d...`
- **See:** [service.py docs](./service_docs.md)

### `SystemCursor`
- **Occurrences:** 2
- **Context:** `from humancursor import SystemCursor`
- **See:** [service.py docs](./service_docs.md)

### `scrape`
- **Occurrences:** 3
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `scrape_tool`
- **Occurrences:** 1
- **Context:** `def scrape_tool(url:str,desktop:Desktop=None)->str:`
- **See:** [service.py docs](./service_docs.md)

### `scraped`
- **Occurrences:** 1
- **Context:** `return f'Scraped the contents of the entire webpage:\n{content}'`
- **See:** [service.py docs](./service_docs.md)

### `scroll`
- **Occurrences:** 5
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `scroll_tool`
- **Occurrences:** 1
- **Context:** `def scroll_tool(loc:tuple[int,int]=None,type:Literal['horizontal','vertical']='vertical',direction:L...`
- **See:** [service.py docs](./service_docs.md)

### `scrolled`
- **Occurrences:** 1
- **Context:** `return f'Scrolled {type} {direction} by {wheel_times} wheel times.'`
- **See:** [service.py docs](./service_docs.md)

### `seconds`
- **Occurrences:** 2
- **Context:** `'Pause execution for specified duration in seconds. Useful for waiting for applications to load, ani...`
- **See:** [service.py docs](./service_docs.md)

### `set`
- **Occurrences:** 1
- **Context:** `'Type text into input fields, text areas, or focused elements. Set clear=True to replace existing te...`
- **See:** [service.py docs](./service_docs.md)

### `shell`
- **Occurrences:** 3
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `shell_tool`
- **Occurrences:** 1
- **Context:** `def shell_tool(command: str,desktop:Desktop=None) -> str:`
- **See:** [service.py docs](./service_docs.md)

### `shift`
- **Occurrences:** 4
- **Context:** `pg.keyDown('Shift')`
- **See:** [service.py docs](./service_docs.md)

### `shortcut`
- **Occurrences:** 6
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `shortcut_tool`
- **Occurrences:** 1
- **Context:** `def shortcut_tool(shortcut:list[str],desktop:Desktop=None):`
- **See:** [service.py docs](./service_docs.md)

### `shortcuts`
- **Occurrences:** 1
- **Context:** `'Execute keyboard shortcuts using key combinations. Pass keys as list (e.g., ["ctrl", "c"] for copy,...`
- **See:** [service.py docs](./service_docs.md)

### `single`
- **Occurrences:** 2
- **Context:** `'Click on UI elements at specific coordinates. Supports left/right/middle mouse buttons and single/d...`
- **See:** [service.py docs](./service_docs.md)

### `sleep`
- **Occurrences:** 5
- **Context:** `pg.sleep(0.05)`
- **See:** [service.py docs](./service_docs.md)

### `source`
- **Occurrences:** 1
- **Context:** `'Drag and drop operation from source coordinates to destination coordinates. Useful for moving files...`
- **See:** [service.py docs](./service_docs.md)

### `space`
- **Occurrences:** 1
- **Context:** `'Press individual keyboard keys. Supports special keys like "enter", "escape", "tab", "space", "back...`
- **See:** [service.py docs](./service_docs.md)

### `special`
- **Occurrences:** 1
- **Context:** `'Press individual keyboard keys. Supports special keys like "enter", "escape", "tab", "space", "back...`
- **See:** [service.py docs](./service_docs.md)

### `specific`
- **Occurrences:** 3
- **Context:** `'Click on UI elements at specific coordinates. Supports left/right/middle mouse buttons and single/d...`
- **See:** [service.py docs](./service_docs.md)

### `specified`
- **Occurrences:** 1
- **Context:** `'Pause execution for specified duration in seconds. Useful for waiting for applications to load, ani...`
- **See:** [service.py docs](./service_docs.md)

### `start`
- **Occurrences:** 3
- **Context:** `'Launch an application present in start menu (e.g., "notepad", "calculator", "chrome")'`
- **See:** [service.py docs](./service_docs.md)

### `state`
- **Occurrences:** 1
- **Context:** `'Click on UI elements at specific coordinates. Supports left/right/middle mouse buttons and single/d...`
- **See:** [service.py docs](./service_docs.md)

### `status`
- **Occurrences:** 6
- **Context:** `_,status=desktop.launch_app(name)`
- **See:** [service.py docs](./service_docs.md)

### `str`
- **Occurrences:** 19
- **Context:** `def done_tool(answer:str,desktop:Desktop=None):`
- **See:** [service.py docs](./service_docs.md)

### `structured`
- **Occurrences:** 1
- **Context:** `'Fetch and convert webpage content to markdown format. Provide full URL including protocol (http/htt...`
- **See:** [service.py docs](./service_docs.md)

### `suitable`
- **Occurrences:** 1
- **Context:** `'Fetch and convert webpage content to markdown format. Provide full URL including protocol (http/htt...`
- **See:** [service.py docs](./service_docs.md)

### `supports`
- **Occurrences:** 2
- **Context:** `'Click on UI elements at specific coordinates. Supports left/right/middle mouse buttons and single/d...`
- **See:** [service.py docs](./service_docs.md)

### `switching`
- **Occurrences:** 1
- **Context:** `'Execute keyboard shortcuts using key combinations. Pass keys as list (e.g., ["ctrl", "c"] for copy,...`
- **See:** [service.py docs](./service_docs.md)

### `system`
- **Occurrences:** 2
- **Context:** `pc.copy(text)  # Copy text to system clipboard`
- **See:** [service.py docs](./service_docs.md)

### `systemcursor`
- **Occurrences:** 2
- **Context:** `from humancursor import SystemCursor`
- **See:** [service.py docs](./service_docs.md)


## T

### `Tool`
- **Occurrences:** 28
- **Context:** `from langchain.tools import tool`
- **See:** [service.py docs](./service_docs.md)

### `Triple`
- **Occurrences:** 2
- **Context:** `'Click on UI elements at specific coordinates. Supports left/right/middle mouse buttons and single/d...`
- **See:** [service.py docs](./service_docs.md)

### `Type`
- **Occurrences:** 8
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `Typed`
- **Occurrences:** 1
- **Context:** `return f'Typed {text} on {control.Name} Element with ControlType {control.ControlTypeName} at ({x},{...`
- **See:** [service.py docs](./service_docs.md)

### `tab`
- **Occurrences:** 2
- **Context:** `'Execute keyboard shortcuts using key combinations. Pass keys as list (e.g., ["ctrl", "c"] for copy,...`
- **See:** [service.py docs](./service_docs.md)

### `target`
- **Occurrences:** 1
- **Context:** `'Type text into input fields, text areas, or focused elements. Set clear=True to replace existing te...`
- **See:** [service.py docs](./service_docs.md)

### `task`
- **Occurrences:** 1
- **Context:** `'''To indicate that the task is completed'''`
- **See:** [service.py docs](./service_docs.md)

### `text`
- **Occurrences:** 17
- **Context:** `def clipboard_tool(mode: Literal['copy', 'paste'], text: str = None,desktop:Desktop=None)->str:`
- **See:** [service.py docs](./service_docs.md)

### `that`
- **Occurrences:** 1
- **Context:** `'''To indicate that the task is completed'''`
- **See:** [service.py docs](./service_docs.md)

### `timeout`
- **Occurrences:** 1
- **Context:** `response=requests.get(url,timeout=10)`
- **See:** [service.py docs](./service_docs.md)

### `times`
- **Occurrences:** 1
- **Context:** `return f'Scrolled {type} {direction} by {wheel_times} wheel times.'`
- **See:** [service.py docs](./service_docs.md)

### `title`
- **Occurrences:** 2
- **Context:** `return f'Failed to launch {name.title()}.'`
- **See:** [service.py docs](./service_docs.md)

### `to_loc`
- **Occurrences:** 6
- **Context:** `def drag_tool(from_loc:tuple[int,int],to_loc:tuple[int,int],desktop:Desktop=None)->str:`
- **See:** [service.py docs](./service_docs.md)

### `tool`
- **Occurrences:** 28
- **Context:** `from langchain.tools import tool`
- **See:** [service.py docs](./service_docs.md)

### `tools`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `triple`
- **Occurrences:** 2
- **Context:** `'Click on UI elements at specific coordinates. Supports left/right/middle mouse buttons and single/d...`
- **See:** [service.py docs](./service_docs.md)

### `tuple`
- **Occurrences:** 6
- **Context:** `def click_tool(loc:tuple[int,int],button:Literal['left','right','middle']='left',clicks:int=1,deskto...`
- **See:** [service.py docs](./service_docs.md)

### `type`
- **Occurrences:** 8
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `type_tool`
- **Occurrences:** 1
- **Context:** `def type_tool(loc:tuple[int,int],text:str,clear:str='false',caret_position:Literal['start','idle','e...`
- **See:** [service.py docs](./service_docs.md)

### `typed`
- **Occurrences:** 1
- **Context:** `return f'Typed {text} on {control.Name} Element with ControlType {control.ControlTypeName} at ({x},{...`
- **See:** [service.py docs](./service_docs.md)

### `typewrite`
- **Occurrences:** 1
- **Context:** `pg.typewrite(text,interval=0.1)`
- **See:** [service.py docs](./service_docs.md)

### `typing`
- **Occurrences:** 1
- **Context:** `from typing import Literal`
- **See:** [service.py docs](./service_docs.md)


## U

### `URL`
- **Occurrences:** 3
- **Context:** `def scrape_tool(url:str,desktop:Desktop=None)->str:`
- **See:** [service.py docs](./service_docs.md)

### `Use`
- **Occurrences:** 7
- **Context:** `'Copy text to clipboard or retrieve current clipboard content. Use "copy" mode with text parameter t...`
- **See:** [service.py docs](./service_docs.md)

### `Useful`
- **Occurrences:** 3
- **Context:** `'Drag and drop operation from source coordinates to destination coordinates. Useful for moving files...`
- **See:** [service.py docs](./service_docs.md)

### `uiautomation`
- **Occurrences:** 1
- **Context:** `import uiautomation as ua`
- **See:** [service.py docs](./service_docs.md)

### `url`
- **Occurrences:** 3
- **Context:** `def scrape_tool(url:str,desktop:Desktop=None)->str:`
- **See:** [service.py docs](./service_docs.md)

### `use`
- **Occurrences:** 7
- **Context:** `'Copy text to clipboard or retrieve current clipboard content. Use "copy" mode with text parameter t...`
- **See:** [service.py docs](./service_docs.md)

### `useful`
- **Occurrences:** 3
- **Context:** `'Drag and drop operation from source coordinates to destination coordinates. Useful for moving files...`
- **See:** [service.py docs](./service_docs.md)

### `using`
- **Occurrences:** 1
- **Context:** `'Execute keyboard shortcuts using key combinations. Pass keys as list (e.g., ["ctrl", "c"] for copy,...`
- **See:** [service.py docs](./service_docs.md)


## V

### `ValueError`
- **Occurrences:** 2
- **Context:** `raise ValueError("No text provided to copy")`
- **See:** [service.py docs](./service_docs.md)

### `valueerror`
- **Occurrences:** 2
- **Context:** `raise ValueError("No text provided to copy")`
- **See:** [service.py docs](./service_docs.md)

### `vertical`
- **Occurrences:** 4
- **Context:** `def scroll_tool(loc:tuple[int,int]=None,type:Literal['horizontal','vertical']='vertical',direction:L...`
- **See:** [service.py docs](./service_docs.md)

### `views`
- **Occurrences:** 1
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)


## W

### `Wait`
- **Occurrences:** 3
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `Waited`
- **Occurrences:** 1
- **Context:** `return f'Waited for {duration} seconds.'`
- **See:** [service.py docs](./service_docs.md)

### `WheelDown`
- **Occurrences:** 2
- **Context:** `ua.WheelDown(wheel_times)`
- **See:** [service.py docs](./service_docs.md)

### `WheelUp`
- **Occurrences:** 2
- **Context:** `ua.WheelUp(wheel_times)`
- **See:** [service.py docs](./service_docs.md)

### `wait`
- **Occurrences:** 3
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `wait_tool`
- **Occurrences:** 1
- **Context:** `def wait_tool(duration:int,desktop:Desktop=None)->str:`
- **See:** [service.py docs](./service_docs.md)

### `waited`
- **Occurrences:** 1
- **Context:** `return f'Waited for {duration} seconds.'`
- **See:** [service.py docs](./service_docs.md)

### `waiting`
- **Occurrences:** 1
- **Context:** `'Pause execution for specified duration in seconds. Useful for waiting for applications to load, ani...`
- **See:** [service.py docs](./service_docs.md)

### `web`
- **Occurrences:** 1
- **Context:** `'Scroll at specific coordinates or current mouse position. Use wheel_times to control scroll amount ...`
- **See:** [service.py docs](./service_docs.md)

### `webpage`
- **Occurrences:** 2
- **Context:** `'Fetch and convert webpage content to markdown format. Provide full URL including protocol (http/htt...`
- **See:** [service.py docs](./service_docs.md)

### `wheel`
- **Occurrences:** 2
- **Context:** `'Scroll at specific coordinates or current mouse position. Use wheel_times to control scroll amount ...`
- **See:** [service.py docs](./service_docs.md)

### `wheel_times`
- **Occurrences:** 7
- **Context:** `def scroll_tool(loc:tuple[int,int]=None,type:Literal['horizontal','vertical']='vertical',direction:L...`
- **See:** [service.py docs](./service_docs.md)

### `wheeldown`
- **Occurrences:** 2
- **Context:** `ua.WheelDown(wheel_times)`
- **See:** [service.py docs](./service_docs.md)

### `wheelup`
- **Occurrences:** 2
- **Context:** `ua.WheelUp(wheel_times)`
- **See:** [service.py docs](./service_docs.md)

### `win`
- **Occurrences:** 1
- **Context:** `'Execute keyboard shortcuts using key combinations. Pass keys as list (e.g., ["ctrl", "c"] for copy,...`
- **See:** [service.py docs](./service_docs.md)

### `windows`
- **Occurrences:** 1
- **Context:** `'Drag and drop operation from source coordinates to destination coordinates. Useful for moving files...`
- **See:** [service.py docs](./service_docs.md)

### `windows_use`
- **Occurrences:** 2
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `windows_use.agent.tools.views`
- **Occurrences:** 1
- **Context:** `from windows_use.agent.tools.views import Click, Type, Launch, Scroll, Drag, Move, Shortcut, Key, Wa...`
- **See:** [service.py docs](./service_docs.md)

### `windows_use.desktop`
- **Occurrences:** 1
- **Context:** `from windows_use.desktop import Desktop`
- **See:** [service.py docs](./service_docs.md)

### `without`
- **Occurrences:** 1
- **Context:** `'Move mouse cursor to specific coordinates without clicking. Useful for hovering over elements or po...`
- **See:** [service.py docs](./service_docs.md)

