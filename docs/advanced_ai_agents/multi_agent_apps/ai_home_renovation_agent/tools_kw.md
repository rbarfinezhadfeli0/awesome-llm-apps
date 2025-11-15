# tools.py - Keywords

**File:** `advanced_ai_agents/multi_agent_apps/ai_home_renovation_agent/tools.py`

**Total Keywords:** 457


## A

### `Args`
- **Occurrences:** 1
- **Context:** `Args:`
- **See:** [tools.py docs](./tools_docs.md)

### `Aspect`
- **Occurrences:** 2
- **Context:** `aspect_ratio: str = Field(default="16:9", description="The desired aspect ratio, e.g., '1:1', '16:9'...`
- **See:** [tools.py docs](./tools_docs.md)

### `Assessor`
- **Occurrences:** 1
- **Context:** `This tool is used when the Visual Assessor detects an uploaded image`
- **See:** [tools.py docs](./tools_docs.md)

### `Asset`
- **Occurrences:** 9
- **Context:** `# Helper Functions for Asset Version Management`
- **See:** [tools.py docs](./tools_docs.md)

### `Available`
- **Occurrences:** 2
- **Context:** `info_lines = ["Available reference images (current room photos & inspiration):"]`
- **See:** [tools.py docs](./tools_docs.md)

### `about`
- **Occurrences:** 2
- **Context:** `"""Get information about all asset versions in the session."""`
- **See:** [tools.py docs](./tools_docs.md)

### `add`
- **Occurrences:** 1
- **Context:** `prompt: str = Field(..., description="The prompt describing the desired changes (e.g., 'make cabinet...`
- **See:** [tools.py docs](./tools_docs.md)

### `adk`
- **Occurrences:** 1
- **Context:** `from google.adk.tools import ToolContext`
- **See:** [tools.py docs](./tools_docs.md)

### `again`
- **Occurrences:** 2
- **Context:** `return "No rendering was generated. Please try again with a more detailed prompt."`
- **See:** [tools.py docs](./tools_docs.md)

### `all`
- **Occurrences:** 5
- **Context:** `# Maintain a list of all versions for this asset`
- **See:** [tools.py docs](./tools_docs.md)

### `allows`
- **Occurrences:** 1
- **Context:** `This tool allows iterative improvements to the rendered image, such as`
- **See:** [tools.py docs](./tools_docs.md)

### `already`
- **Occurrences:** 1
- **Context:** `# Note: This assumes image_data is already in the right format`
- **See:** [tools.py docs](./tools_docs.md)

### `angle`
- **Occurrences:** 2
- **Context:** `- Specific camera angle (wide-angle, eye-level perspective)`
- **See:** [tools.py docs](./tools_docs.md)

### `any`
- **Occurrences:** 2
- **Context:** `# Log any text responses`
- **See:** [tools.py docs](./tools_docs.md)

### `append`
- **Occurrences:** 6
- **Context:** `tool_context.state[asset_history_key].append({"version": version, "filename": filename})`
- **See:** [tools.py docs](./tools_docs.md)

### `args`
- **Occurrences:** 1
- **Context:** `Args:`
- **See:** [tools.py docs](./tools_docs.md)

### `artifact`
- **Occurrences:** 25
- **Context:** `"""Load a reference image artifact by filename."""`
- **See:** [tools.py docs](./tools_docs.md)

### `artifact_filename`
- **Occurrences:** 13
- **Context:** `artifact_filename: str = Field(..., description="The filename of the rendering artifact to edit.")`
- **See:** [tools.py docs](./tools_docs.md)

### `artifact_name`
- **Occurrences:** 9
- **Context:** `artifact_name: str,`
- **See:** [tools.py docs](./tools_docs.md)

### `aspect`
- **Occurrences:** 2
- **Context:** `aspect_ratio: str = Field(default="16:9", description="The desired aspect ratio, e.g., '1:1', '16:9'...`
- **See:** [tools.py docs](./tools_docs.md)

### `aspect_ratio`
- **Occurrences:** 2
- **Context:** `aspect_ratio: str = Field(default="16:9", description="The desired aspect ratio, e.g., '1:1', '16:9'...`
- **See:** [tools.py docs](./tools_docs.md)

### `assessor`
- **Occurrences:** 1
- **Context:** `This tool is used when the Visual Assessor detects an uploaded image`
- **See:** [tools.py docs](./tools_docs.md)

### `asset`
- **Occurrences:** 9
- **Context:** `# Helper Functions for Asset Version Management`
- **See:** [tools.py docs](./tools_docs.md)

### `asset_filenames`
- **Occurrences:** 4
- **Context:** `if "asset_filenames" not in tool_context.state:`
- **See:** [tools.py docs](./tools_docs.md)

### `asset_history_key`
- **Occurrences:** 4
- **Context:** `asset_history_key = f"{asset_name}_history"`
- **See:** [tools.py docs](./tools_docs.md)

### `asset_name`
- **Occurrences:** 29
- **Context:** `def get_next_version_number(tool_context: ToolContext, asset_name: str) -> int:`
- **See:** [tools.py docs](./tools_docs.md)

### `asset_versions`
- **Occurrences:** 10
- **Context:** `asset_versions = tool_context.state.get("asset_versions", {})`
- **See:** [tools.py docs](./tools_docs.md)

### `assumes`
- **Occurrences:** 1
- **Context:** `# Note: This assumes image_data is already in the right format`
- **See:** [tools.py docs](./tools_docs.md)

### `async`
- **Occurrences:** 6
- **Context:** `async def load_reference_image(tool_context: ToolContext, filename: str):`
- **See:** [tools.py docs](./tools_docs.md)

### `automatically`
- **Occurrences:** 1
- **Context:** `asset_name: str = Field(default="renovation_rendering", description="Base name for the rendering (wi...`
- **See:** [tools.py docs](./tools_docs.md)

### `available`
- **Occurrences:** 2
- **Context:** `info_lines = ["Available reference images (current room photos & inspiration):"]`
- **See:** [tools.py docs](./tools_docs.md)

### `await`
- **Occurrences:** 8
- **Context:** `loaded_part = await tool_context.load_artifact(filename)`
- **See:** [tools.py docs](./tools_docs.md)


## B

### `Base`
- **Occurrences:** 1
- **Context:** `asset_name: str = Field(default="renovation_rendering", description="Base name for the rendering (wi...`
- **See:** [tools.py docs](./tools_docs.md)

### `Base64`
- **Occurrences:** 1
- **Context:** `image_data: Base64 encoded image data or image bytes`
- **See:** [tools.py docs](./tools_docs.md)

### `BaseModel`
- **Occurrences:** 3
- **Context:** `from pydantic import BaseModel, Field`
- **See:** [tools.py docs](./tools_docs.md)

### `Build`
- **Occurrences:** 3
- **Context:** `# Build the enhanced prompt`
- **See:** [tools.py docs](./tools_docs.md)

### `base`
- **Occurrences:** 1
- **Context:** `asset_name: str = Field(default="renovation_rendering", description="Base name for the rendering (wi...`
- **See:** [tools.py docs](./tools_docs.md)

### `base64`
- **Occurrences:** 1
- **Context:** `image_data: Base64 encoded image data or image bytes`
- **See:** [tools.py docs](./tools_docs.md)

### `base_name`
- **Occurrences:** 2
- **Context:** `base_name = inputs.artifact_filename.split('_v')[0] if '_v' in inputs.artifact_filename else "renova...`
- **See:** [tools.py docs](./tools_docs.md)

### `base_rewrite_prompt`
- **Occurrences:** 4
- **Context:** `base_rewrite_prompt = f"""`
- **See:** [tools.py docs](./tools_docs.md)

### `based`
- **Occurrences:** 4
- **Context:** `Generates a photorealistic rendering of a renovated space based on the design plan.`
- **See:** [tools.py docs](./tools_docs.md)

### `basemodel`
- **Occurrences:** 3
- **Context:** `from pydantic import BaseModel, Field`
- **See:** [tools.py docs](./tools_docs.md)

### `bathroom_spa`
- **Occurrences:** 1
- **Context:** `asset_name: str = Field(default="renovation_rendering", description="Base name for the rendering (wi...`
- **See:** [tools.py docs](./tools_docs.md)

### `been`
- **Occurrences:** 3
- **Context:** `return "No renovation renderings have been created yet."`
- **See:** [tools.py docs](./tools_docs.md)

### `build`
- **Occurrences:** 3
- **Context:** `# Build the enhanced prompt`
- **See:** [tools.py docs](./tools_docs.md)

### `bytes`
- **Occurrences:** 1
- **Context:** `image_data: Base64 encoded image data or image bytes`
- **See:** [tools.py docs](./tools_docs.md)


## C

### `Client`
- **Occurrences:** 7
- **Context:** `client = genai.Client()`
- **See:** [tools.py docs](./tools_docs.md)

### `Configure`
- **Occurrences:** 1
- **Context:** `# Configure logging`
- **See:** [tools.py docs](./tools_docs.md)

### `Content`
- **Occurrences:** 15
- **Context:** `# Build content parts`
- **See:** [tools.py docs](./tools_docs.md)

### `Coordinator`
- **Occurrences:** 1
- **Context:** `and wants to make it available for the Project Coordinator to edit.`
- **See:** [tools.py docs](./tools_docs.md)

### `Could`
- **Occurrences:** 1
- **Context:** `return f"❌ Could not find rendering artifact: {inputs.artifact_filename}"`
- **See:** [tools.py docs](./tools_docs.md)

### `Create`
- **Occurrences:** 6
- **Context:** `"""Create a versioned filename for an asset."""`
- **See:** [tools.py docs](./tools_docs.md)

### `Current`
- **Occurrences:** 9
- **Context:** `info_lines = ["Current renovation renderings:"]`
- **See:** [tools.py docs](./tools_docs.md)

### `cabinets`
- **Occurrences:** 1
- **Context:** `prompt: str = Field(..., description="The prompt describing the desired changes (e.g., 'make cabinet...`
- **See:** [tools.py docs](./tools_docs.md)

### `camera`
- **Occurrences:** 1
- **Context:** `- Specific camera angle (wide-angle, eye-level perspective)`
- **See:** [tools.py docs](./tools_docs.md)

### `can`
- **Occurrences:** 2
- **Context:** `representations of renovation plans. It can optionally use current room photos`
- **See:** [tools.py docs](./tools_docs.md)

### `candidates`
- **Occurrences:** 12
- **Context:** `chunk.candidates is None`
- **See:** [tools.py docs](./tools_docs.md)

### `capabilities`
- **Occurrences:** 1
- **Context:** `This tool uses Gemini 2.5 Flash's image generation capabilities to create visual`
- **See:** [tools.py docs](./tools_docs.md)

### `change`
- **Occurrences:** 1
- **Context:** `prompt: str = Field(..., description="The prompt describing the desired changes (e.g., 'make cabinet...`
- **See:** [tools.py docs](./tools_docs.md)

### `changes`
- **Occurrences:** 1
- **Context:** `prompt: str = Field(..., description="The prompt describing the desired changes (e.g., 'make cabinet...`
- **See:** [tools.py docs](./tools_docs.md)

### `changing`
- **Occurrences:** 1
- **Context:** `changing colors, materials, lighting, or layout elements.`
- **See:** [tools.py docs](./tools_docs.md)

### `chunk`
- **Occurrences:** 20
- **Context:** `for chunk in client.models.generate_content_stream(`
- **See:** [tools.py docs](./tools_docs.md)

### `class`
- **Occurrences:** 2
- **Context:** `class GenerateRenovationRenderingInput(BaseModel):`
- **See:** [tools.py docs](./tools_docs.md)

### `client`
- **Occurrences:** 7
- **Context:** `client = genai.Client()`
- **See:** [tools.py docs](./tools_docs.md)

### `colors`
- **Occurrences:** 3
- **Context:** `prompt: str = Field(..., description="A detailed description of the renovated space to generate. Inc...`
- **See:** [tools.py docs](./tools_docs.md)

### `config`
- **Occurrences:** 2
- **Context:** `config=generate_content_config,`
- **See:** [tools.py docs](./tools_docs.md)

### `configure`
- **Occurrences:** 1
- **Context:** `# Configure logging`
- **See:** [tools.py docs](./tools_docs.md)

### `content`
- **Occurrences:** 15
- **Context:** `# Build content parts`
- **See:** [tools.py docs](./tools_docs.md)

### `content_parts`
- **Occurrences:** 6
- **Context:** `content_parts = [types.Part.from_text(text=rewritten_prompt)]`
- **See:** [tools.py docs](./tools_docs.md)

### `contents`
- **Occurrences:** 7
- **Context:** `contents=base_rewrite_prompt`
- **See:** [tools.py docs](./tools_docs.md)

### `context`
- **Occurrences:** 1
- **Context:** `tool_context: The tool context`
- **See:** [tools.py docs](./tools_docs.md)

### `continue`
- **Occurrences:** 2
- **Context:** `continue`
- **See:** [tools.py docs](./tools_docs.md)

### `coordinator`
- **Occurrences:** 1
- **Context:** `and wants to make it available for the Project Coordinator to edit.`
- **See:** [tools.py docs](./tools_docs.md)

### `could`
- **Occurrences:** 1
- **Context:** `return f"❌ Could not find rendering artifact: {inputs.artifact_filename}"`
- **See:** [tools.py docs](./tools_docs.md)

### `create`
- **Occurrences:** 6
- **Context:** `"""Create a versioned filename for an asset."""`
- **See:** [tools.py docs](./tools_docs.md)

### `create_versioned_filename`
- **Occurrences:** 3
- **Context:** `def create_versioned_filename(asset_name: str, version: int, file_extension: str = "png") -> str:`
- **See:** [tools.py docs](./tools_docs.md)

### `created`
- **Occurrences:** 2
- **Context:** `return "No renovation renderings have been created yet."`
- **See:** [tools.py docs](./tools_docs.md)

### `current`
- **Occurrences:** 9
- **Context:** `info_lines = ["Current renovation renderings:"]`
- **See:** [tools.py docs](./tools_docs.md)

### `current_asset_name`
- **Occurrences:** 6
- **Context:** `tool_context.state["current_asset_name"] = inputs.asset_name`
- **See:** [tools.py docs](./tools_docs.md)

### `current_photo_part`
- **Occurrences:** 3
- **Context:** `current_photo_part = await load_reference_image(tool_context, inputs.current_room_photo)`
- **See:** [tools.py docs](./tools_docs.md)

### `current_room`
- **Occurrences:** 3
- **Context:** `image_type: str = "current_room"`
- **See:** [tools.py docs](./tools_docs.md)

### `current_room_1`
- **Occurrences:** 1
- **Context:** `artifact_name: Name to save the artifact as (e.g., "current_room_1", "inspiration_1")`
- **See:** [tools.py docs](./tools_docs.md)

### `current_room_artifact`
- **Occurrences:** 1
- **Context:** `tool_context.state["current_room_artifact"] = artifact_name`
- **See:** [tools.py docs](./tools_docs.md)

### `current_room_photo`
- **Occurrences:** 4
- **Context:** `current_room_photo: str = Field(default=None, description="Optional: filename of the current room ph...`
- **See:** [tools.py docs](./tools_docs.md)

### `current_version`
- **Occurrences:** 4
- **Context:** `current_version = asset_versions.get(asset_name, 0)`
- **See:** [tools.py docs](./tools_docs.md)


## D

### `Default`
- **Occurrences:** 7
- **Context:** `aspect_ratio: str = Field(default="16:9", description="The desired aspect ratio, e.g., '1:1', '16:9'...`
- **See:** [tools.py docs](./tools_docs.md)

### `Determine`
- **Occurrences:** 1
- **Context:** `# Determine asset name and generate versioned filename`
- **See:** [tools.py docs](./tools_docs.md)

### `darker`
- **Occurrences:** 1
- **Context:** `prompt: str = Field(..., description="The prompt describing the desired changes (e.g., 'make cabinet...`
- **See:** [tools.py docs](./tools_docs.md)

### `data`
- **Occurrences:** 6
- **Context:** `if chunk.candidates[0].content.parts[0].inline_data and chunk.candidates[0].content.parts[0].inline_...`
- **See:** [tools.py docs](./tools_docs.md)

### `def`
- **Occurrences:** 12
- **Context:** `def get_next_version_number(tool_context: ToolContext, asset_name: str) -> int:`
- **See:** [tools.py docs](./tools_docs.md)

### `default`
- **Occurrences:** 7
- **Context:** `aspect_ratio: str = Field(default="16:9", description="The desired aspect ratio, e.g., '1:1', '16:9'...`
- **See:** [tools.py docs](./tools_docs.md)

### `defaults`
- **Occurrences:** 1
- **Context:** `asset_name: str = Field(default=None, description="Optional: specify asset name for the new version ...`
- **See:** [tools.py docs](./tools_docs.md)

### `describing`
- **Occurrences:** 1
- **Context:** `prompt: str = Field(..., description="The prompt describing the desired changes (e.g., 'make cabinet...`
- **See:** [tools.py docs](./tools_docs.md)

### `description`
- **Occurrences:** 11
- **Context:** `prompt: str = Field(..., description="A detailed description of the renovated space to generate. Inc...`
- **See:** [tools.py docs](./tools_docs.md)

### `descriptive`
- **Occurrences:** 1
- **Context:** `asset_name: str = Field(default="renovation_rendering", description="Base name for the rendering (wi...`
- **See:** [tools.py docs](./tools_docs.md)

### `design`
- **Occurrences:** 4
- **Context:** `Generates a photorealistic rendering of a renovated space based on the design plan.`
- **See:** [tools.py docs](./tools_docs.md)

### `desired`
- **Occurrences:** 2
- **Context:** `aspect_ratio: str = Field(default="16:9", description="The desired aspect ratio, e.g., '1:1', '16:9'...`
- **See:** [tools.py docs](./tools_docs.md)

### `detailed`
- **Occurrences:** 4
- **Context:** `prompt: str = Field(..., description="A detailed description of the renovated space to generate. Inc...`
- **See:** [tools.py docs](./tools_docs.md)

### `details`
- **Occurrences:** 1
- **Context:** `- Texture and finish details`
- **See:** [tools.py docs](./tools_docs.md)

### `detects`
- **Occurrences:** 1
- **Context:** `This tool is used when the Visual Assessor detects an uploaded image`
- **See:** [tools.py docs](./tools_docs.md)

### `determine`
- **Occurrences:** 1
- **Context:** `# Determine asset name and generate versioned filename`
- **See:** [tools.py docs](./tools_docs.md)

### `dimensions`
- **Occurrences:** 1
- **Context:** `- Spatial layout and dimensions`
- **See:** [tools.py docs](./tools_docs.md)

### `dotenv`
- **Occurrences:** 1
- **Context:** `from dotenv import load_dotenv`
- **See:** [tools.py docs](./tools_docs.md)


## E

### `Edit`
- **Occurrences:** 5
- **Context:** `artifact_filename: str = Field(..., description="The filename of the rendering artifact to edit.")`
- **See:** [tools.py docs](./tools_docs.md)

### `EditRenovationRenderingInput`
- **Occurrences:** 3
- **Context:** `class EditRenovationRenderingInput(BaseModel):`
- **See:** [tools.py docs](./tools_docs.md)

### `Editing`
- **Occurrences:** 6
- **Context:** `# Image Editing Tool`
- **See:** [tools.py docs](./tools_docs.md)

### `Edits`
- **Occurrences:** 1
- **Context:** `Edits an existing renovation rendering based on feedback or refinements.`
- **See:** [tools.py docs](./tools_docs.md)

### `Enhance`
- **Occurrences:** 1
- **Context:** `Enhance this to be a professional interior photography prompt that includes:`
- **See:** [tools.py docs](./tools_docs.md)

### `Enhanced`
- **Occurrences:** 3
- **Context:** `# Build the enhanced prompt`
- **See:** [tools.py docs](./tools_docs.md)

### `Error`
- **Occurrences:** 20
- **Context:** `logger.error(f"Error loading reference image {filename}: {e}")`
- **See:** [tools.py docs](./tools_docs.md)

### `Exact`
- **Occurrences:** 1
- **Context:** `- Exact colors and materials mentioned`
- **See:** [tools.py docs](./tools_docs.md)

### `Exception`
- **Occurrences:** 7
- **Context:** `except Exception as e:`
- **See:** [tools.py docs](./tools_docs.md)

### `Extract`
- **Occurrences:** 1
- **Context:** `# Extract from filename`
- **See:** [tools.py docs](./tools_docs.md)

### `edit`
- **Occurrences:** 5
- **Context:** `artifact_filename: str = Field(..., description="The filename of the rendering artifact to edit.")`
- **See:** [tools.py docs](./tools_docs.md)

### `edit_renovation_rendering`
- **Occurrences:** 2
- **Context:** `async def edit_renovation_rendering(tool_context: ToolContext, inputs: EditRenovationRenderingInput)...`
- **See:** [tools.py docs](./tools_docs.md)

### `edited`
- **Occurrences:** 6
- **Context:** `# Save the edited image as an artifact`
- **See:** [tools.py docs](./tools_docs.md)

### `edited_artifact_filename`
- **Occurrences:** 7
- **Context:** `edited_artifact_filename = create_versioned_filename(asset_name, version)`
- **See:** [tools.py docs](./tools_docs.md)

### `edited_image_part`
- **Occurrences:** 2
- **Context:** `edited_image_part = types.Part(inline_data=inline_data)`
- **See:** [tools.py docs](./tools_docs.md)

### `editing`
- **Occurrences:** 6
- **Context:** `# Image Editing Tool`
- **See:** [tools.py docs](./tools_docs.md)

### `editrenovationrenderinginput`
- **Occurrences:** 3
- **Context:** `class EditRenovationRenderingInput(BaseModel):`
- **See:** [tools.py docs](./tools_docs.md)

### `edits`
- **Occurrences:** 1
- **Context:** `Edits an existing renovation rendering based on feedback or refinements.`
- **See:** [tools.py docs](./tools_docs.md)

### `elements`
- **Occurrences:** 2
- **Context:** `base_rewrite_prompt += "\nUse the provided reference image(s) as inspiration for style, layout, or v...`
- **See:** [tools.py docs](./tools_docs.md)

### `elif`
- **Occurrences:** 1
- **Context:** `elif image_type == "inspiration":`
- **See:** [tools.py docs](./tools_docs.md)

### `encoded`
- **Occurrences:** 1
- **Context:** `image_data: Base64 encoded image data or image bytes`
- **See:** [tools.py docs](./tools_docs.md)

### `enhance`
- **Occurrences:** 1
- **Context:** `Enhance this to be a professional interior photography prompt that includes:`
- **See:** [tools.py docs](./tools_docs.md)

### `enhanced`
- **Occurrences:** 3
- **Context:** `# Build the enhanced prompt`
- **See:** [tools.py docs](./tools_docs.md)

### `environ`
- **Occurrences:** 4
- **Context:** `if "GEMINI_API_KEY" not in os.environ and "GOOGLE_API_KEY" not in os.environ:`
- **See:** [tools.py docs](./tools_docs.md)

### `environment`
- **Occurrences:** 2
- **Context:** `raise ValueError("GEMINI_API_KEY or GOOGLE_API_KEY environment variable not set.")`
- **See:** [tools.py docs](./tools_docs.md)

### `error`
- **Occurrences:** 20
- **Context:** `logger.error(f"Error loading reference image {filename}: {e}")`
- **See:** [tools.py docs](./tools_docs.md)

### `exact`
- **Occurrences:** 1
- **Context:** `- Exact colors and materials mentioned`
- **See:** [tools.py docs](./tools_docs.md)

### `except`
- **Occurrences:** 7
- **Context:** `except Exception as e:`
- **See:** [tools.py docs](./tools_docs.md)

### `exception`
- **Occurrences:** 7
- **Context:** `except Exception as e:`
- **See:** [tools.py docs](./tools_docs.md)

### `existing`
- **Occurrences:** 2
- **Context:** `Edits an existing renovation rendering based on feedback or refinements.`
- **See:** [tools.py docs](./tools_docs.md)

### `extend`
- **Occurrences:** 1
- **Context:** `content_parts.extend(reference_images)`
- **See:** [tools.py docs](./tools_docs.md)

### `extract`
- **Occurrences:** 1
- **Context:** `# Extract from filename`
- **See:** [tools.py docs](./tools_docs.md)

### `eye`
- **Occurrences:** 1
- **Context:** `- Specific camera angle (wide-angle, eye-level perspective)`
- **See:** [tools.py docs](./tools_docs.md)


## F

### `Field`
- **Occurrences:** 10
- **Context:** `from pydantic import BaseModel, Field`
- **See:** [tools.py docs](./tools_docs.md)

### `Flash`
- **Occurrences:** 4
- **Context:** `This tool uses Gemini 2.5 Flash's image generation capabilities to create visual`
- **See:** [tools.py docs](./tools_docs.md)

### `Functions`
- **Occurrences:** 1
- **Context:** `# Helper Functions for Asset Version Management`
- **See:** [tools.py docs](./tools_docs.md)

### `feedback`
- **Occurrences:** 2
- **Context:** `Edits an existing renovation rendering based on feedback or refinements.`
- **See:** [tools.py docs](./tools_docs.md)

### `field`
- **Occurrences:** 10
- **Context:** `from pydantic import BaseModel, Field`
- **See:** [tools.py docs](./tools_docs.md)

### `file_extension`
- **Occurrences:** 2
- **Context:** `def create_versioned_filename(asset_name: str, version: int, file_extension: str = "png") -> str:`
- **See:** [tools.py docs](./tools_docs.md)

### `filename`
- **Occurrences:** 28
- **Context:** `def update_asset_version(tool_context: ToolContext, asset_name: str, version: int, filename: str) ->...`
- **See:** [tools.py docs](./tools_docs.md)

### `find`
- **Occurrences:** 1
- **Context:** `return f"❌ Could not find rendering artifact: {inputs.artifact_filename}"`
- **See:** [tools.py docs](./tools_docs.md)

### `finish`
- **Occurrences:** 1
- **Context:** `- Texture and finish details`
- **See:** [tools.py docs](./tools_docs.md)

### `fixture`
- **Occurrences:** 1
- **Context:** `- Realistic lighting (natural light from windows, fixture types)`
- **See:** [tools.py docs](./tools_docs.md)

### `fixtures`
- **Occurrences:** 1
- **Context:** `prompt: str = Field(..., description="A detailed description of the renovated space to generate. Inc...`
- **See:** [tools.py docs](./tools_docs.md)

### `flash`
- **Occurrences:** 4
- **Context:** `This tool uses Gemini 2.5 Flash's image generation capabilities to create visual`
- **See:** [tools.py docs](./tools_docs.md)

### `floor`
- **Occurrences:** 1
- **Context:** `prompt: str = Field(..., description="The prompt describing the desired changes (e.g., 'make cabinet...`
- **See:** [tools.py docs](./tools_docs.md)

### `format`
- **Occurrences:** 1
- **Context:** `# Note: This assumes image_data is already in the right format`
- **See:** [tools.py docs](./tools_docs.md)

### `found`
- **Occurrences:** 1
- **Context:** `logger.warning(f"Reference image not found: {filename}")`
- **See:** [tools.py docs](./tools_docs.md)

### `from_text`
- **Occurrences:** 2
- **Context:** `content_parts = [types.Part.from_text(text=rewritten_prompt)]`
- **See:** [tools.py docs](./tools_docs.md)

### `functions`
- **Occurrences:** 1
- **Context:** `# Helper Functions for Asset Version Management`
- **See:** [tools.py docs](./tools_docs.md)


## G

### `Gemini`
- **Occurrences:** 4
- **Context:** `This tool uses Gemini 2.5 Flash's image generation capabilities to create visual`
- **See:** [tools.py docs](./tools_docs.md)

### `Generate`
- **Occurrences:** 4
- **Context:** `prompt: str = Field(..., description="A detailed description of the renovated space to generate. Inc...`
- **See:** [tools.py docs](./tools_docs.md)

### `GenerateContentConfig`
- **Occurrences:** 2
- **Context:** `generate_content_config = types.GenerateContentConfig(`
- **See:** [tools.py docs](./tools_docs.md)

### `GenerateRenovationRenderingInput`
- **Occurrences:** 3
- **Context:** `class GenerateRenovationRenderingInput(BaseModel):`
- **See:** [tools.py docs](./tools_docs.md)

### `Generates`
- **Occurrences:** 1
- **Context:** `Generates a photorealistic rendering of a renovated space based on the design plan.`
- **See:** [tools.py docs](./tools_docs.md)

### `Generating`
- **Occurrences:** 3
- **Context:** `Create a highly detailed, photorealistic prompt for generating an interior design image.`
- **See:** [tools.py docs](./tools_docs.md)

### `Generation`
- **Occurrences:** 3
- **Context:** `# Image Generation Tool`
- **See:** [tools.py docs](./tools_docs.md)

### `Get`
- **Occurrences:** 17
- **Context:** `"""Get the next version number for a given asset name."""`
- **See:** [tools.py docs](./tools_docs.md)

### `gemini`
- **Occurrences:** 4
- **Context:** `This tool uses Gemini 2.5 Flash's image generation capabilities to create visual`
- **See:** [tools.py docs](./tools_docs.md)

### `gemini_api_key`
- **Occurrences:** 4
- **Context:** `if "GEMINI_API_KEY" not in os.environ and "GOOGLE_API_KEY" not in os.environ:`
- **See:** [tools.py docs](./tools_docs.md)

### `genai`
- **Occurrences:** 4
- **Context:** `from google import genai`
- **See:** [tools.py docs](./tools_docs.md)

### `generate`
- **Occurrences:** 4
- **Context:** `prompt: str = Field(..., description="A detailed description of the renovated space to generate. Inc...`
- **See:** [tools.py docs](./tools_docs.md)

### `generate_content`
- **Occurrences:** 1
- **Context:** `rewritten_prompt_response = client.models.generate_content(`
- **See:** [tools.py docs](./tools_docs.md)

### `generate_content_config`
- **Occurrences:** 4
- **Context:** `generate_content_config = types.GenerateContentConfig(`
- **See:** [tools.py docs](./tools_docs.md)

### `generate_content_stream`
- **Occurrences:** 2
- **Context:** `for chunk in client.models.generate_content_stream(`
- **See:** [tools.py docs](./tools_docs.md)

### `generate_renovation_rendering`
- **Occurrences:** 2
- **Context:** `async def generate_renovation_rendering(tool_context: ToolContext, inputs: GenerateRenovationRenderi...`
- **See:** [tools.py docs](./tools_docs.md)

### `generatecontentconfig`
- **Occurrences:** 2
- **Context:** `generate_content_config = types.GenerateContentConfig(`
- **See:** [tools.py docs](./tools_docs.md)

### `generated`
- **Occurrences:** 3
- **Context:** `return f"✅ Renovation rendering generated successfully!\n\nSaved as: **{artifact_filename}** (versio...`
- **See:** [tools.py docs](./tools_docs.md)

### `generaterenovationrenderinginput`
- **Occurrences:** 3
- **Context:** `class GenerateRenovationRenderingInput(BaseModel):`
- **See:** [tools.py docs](./tools_docs.md)

### `generates`
- **Occurrences:** 1
- **Context:** `Generates a photorealistic rendering of a renovated space based on the design plan.`
- **See:** [tools.py docs](./tools_docs.md)

### `generating`
- **Occurrences:** 3
- **Context:** `Create a highly detailed, photorealistic prompt for generating an interior design image.`
- **See:** [tools.py docs](./tools_docs.md)

### `generation`
- **Occurrences:** 3
- **Context:** `# Image Generation Tool`
- **See:** [tools.py docs](./tools_docs.md)

### `get`
- **Occurrences:** 17
- **Context:** `"""Get the next version number for a given asset name."""`
- **See:** [tools.py docs](./tools_docs.md)

### `get_asset_versions_info`
- **Occurrences:** 2
- **Context:** `def get_asset_versions_info(tool_context: ToolContext) -> str:`
- **See:** [tools.py docs](./tools_docs.md)

### `get_latest_reference_image_filename`
- **Occurrences:** 3
- **Context:** `def get_latest_reference_image_filename(tool_context: ToolContext) -> str:`
- **See:** [tools.py docs](./tools_docs.md)

### `get_next_version_number`
- **Occurrences:** 3
- **Context:** `def get_next_version_number(tool_context: ToolContext, asset_name: str) -> int:`
- **See:** [tools.py docs](./tools_docs.md)

### `get_reference_images_info`
- **Occurrences:** 2
- **Context:** `def get_reference_images_info(tool_context: ToolContext) -> str:`
- **See:** [tools.py docs](./tools_docs.md)

### `getlogger`
- **Occurrences:** 1
- **Context:** `logger = logging.getLogger(__name__)`
- **See:** [tools.py docs](./tools_docs.md)

### `given`
- **Occurrences:** 1
- **Context:** `"""Get the next version number for a given asset name."""`
- **See:** [tools.py docs](./tools_docs.md)

### `google`
- **Occurrences:** 3
- **Context:** `from google import genai`
- **See:** [tools.py docs](./tools_docs.md)

### `google.adk.tools`
- **Occurrences:** 1
- **Context:** `from google.adk.tools import ToolContext`
- **See:** [tools.py docs](./tools_docs.md)

### `google.genai`
- **Occurrences:** 1
- **Context:** `from google.genai import types`
- **See:** [tools.py docs](./tools_docs.md)

### `google_api_key`
- **Occurrences:** 4
- **Context:** `if "GEMINI_API_KEY" not in os.environ and "GOOGLE_API_KEY" not in os.environ:`
- **See:** [tools.py docs](./tools_docs.md)

### `guide`
- **Occurrences:** 2
- **Context:** `inspiration_image: str = Field(default=None, description="Optional: filename of an inspiration image...`
- **See:** [tools.py docs](./tools_docs.md)


## H

### `Handle`
- **Occurrences:** 2
- **Context:** `# Handle reference images (current room photo or inspiration)`
- **See:** [tools.py docs](./tools_docs.md)

### `Helper`
- **Occurrences:** 1
- **Context:** `# Helper Functions for Asset Version Management`
- **See:** [tools.py docs](./tools_docs.md)

### `handle`
- **Occurrences:** 2
- **Context:** `# Handle reference images (current room photo or inspiration)`
- **See:** [tools.py docs](./tools_docs.md)

### `hardwood`
- **Occurrences:** 1
- **Context:** `prompt: str = Field(..., description="The prompt describing the desired changes (e.g., 'make cabinet...`
- **See:** [tools.py docs](./tools_docs.md)

### `has`
- **Occurrences:** 1
- **Context:** `return f"✅ Rendering edited successfully!\n\nSaved as: **{edited_artifact_filename}** (version {vers...`
- **See:** [tools.py docs](./tools_docs.md)

### `hasattr`
- **Occurrences:** 2
- **Context:** `if hasattr(chunk, 'text') and chunk.text:`
- **See:** [tools.py docs](./tools_docs.md)

### `have`
- **Occurrences:** 2
- **Context:** `return "No renovation renderings have been created yet."`
- **See:** [tools.py docs](./tools_docs.md)

### `helper`
- **Occurrences:** 1
- **Context:** `# Helper Functions for Asset Version Management`
- **See:** [tools.py docs](./tools_docs.md)

### `highly`
- **Occurrences:** 1
- **Context:** `Create a highly detailed, photorealistic prompt for generating an interior design image.`
- **See:** [tools.py docs](./tools_docs.md)

### `history`
- **Occurrences:** 2
- **Context:** `history = tool_context.state.get(history_key, [])`
- **See:** [tools.py docs](./tools_docs.md)

### `history_key`
- **Occurrences:** 2
- **Context:** `history_key = f"{asset_name}_history"`
- **See:** [tools.py docs](./tools_docs.md)


## I

### `IMAGE`
- **Occurrences:** 34
- **Context:** `"""Load a reference image artifact by filename."""`
- **See:** [tools.py docs](./tools_docs.md)

### `Image`
- **Occurrences:** 34
- **Context:** `"""Load a reference image artifact by filename."""`
- **See:** [tools.py docs](./tools_docs.md)

### `Important`
- **Occurrences:** 1
- **Context:** `base_rewrite_prompt += "\n\n**Important:** Output your prompt as a single detailed paragraph optimiz...`
- **See:** [tools.py docs](./tools_docs.md)

### `Include`
- **Occurrences:** 1
- **Context:** `prompt: str = Field(..., description="A detailed description of the renovated space to generate. Inc...`
- **See:** [tools.py docs](./tools_docs.md)

### `Input`
- **Occurrences:** 1
- **Context:** `# Pydantic Input Models`
- **See:** [tools.py docs](./tools_docs.md)

### `image`
- **Occurrences:** 34
- **Context:** `"""Load a reference image artifact by filename."""`
- **See:** [tools.py docs](./tools_docs.md)

### `image_data`
- **Occurrences:** 4
- **Context:** `image_data: str,`
- **See:** [tools.py docs](./tools_docs.md)

### `image_part`
- **Occurrences:** 2
- **Context:** `image_part = types.Part(inline_data=inline_data)`
- **See:** [tools.py docs](./tools_docs.md)

### `image_type`
- **Occurrences:** 8
- **Context:** `image_type = info.get("type", "reference")`
- **See:** [tools.py docs](./tools_docs.md)

### `images`
- **Occurrences:** 6
- **Context:** `"""Get information about all reference images (current room/inspiration) uploaded in the session."""`
- **See:** [tools.py docs](./tools_docs.md)

### `important`
- **Occurrences:** 1
- **Context:** `base_rewrite_prompt += "\n\n**Important:** Output your prompt as a single detailed paragraph optimiz...`
- **See:** [tools.py docs](./tools_docs.md)

### `improvements`
- **Occurrences:** 1
- **Context:** `This tool allows iterative improvements to the rendered image, such as`
- **See:** [tools.py docs](./tools_docs.md)

### `include`
- **Occurrences:** 1
- **Context:** `prompt: str = Field(..., description="A detailed description of the renovated space to generate. Inc...`
- **See:** [tools.py docs](./tools_docs.md)

### `includes`
- **Occurrences:** 1
- **Context:** `Enhance this to be a professional interior photography prompt that includes:`
- **See:** [tools.py docs](./tools_docs.md)

### `incrementing`
- **Occurrences:** 1
- **Context:** `asset_name: str = Field(default=None, description="Optional: specify asset name for the new version ...`
- **See:** [tools.py docs](./tools_docs.md)

### `info`
- **Occurrences:** 18
- **Context:** `for filename, info in reference_images.items():`
- **See:** [tools.py docs](./tools_docs.md)

### `info_lines`
- **Occurrences:** 6
- **Context:** `info_lines = ["Current renovation renderings:"]`
- **See:** [tools.py docs](./tools_docs.md)

### `information`
- **Occurrences:** 2
- **Context:** `"""Get information about all asset versions in the session."""`
- **See:** [tools.py docs](./tools_docs.md)

### `inline`
- **Occurrences:** 2
- **Context:** `# Create a Part object from the inline data`
- **See:** [tools.py docs](./tools_docs.md)

### `inline_data`
- **Occurrences:** 12
- **Context:** `if chunk.candidates[0].content.parts[0].inline_data and chunk.candidates[0].content.parts[0].inline_...`
- **See:** [tools.py docs](./tools_docs.md)

### `input`
- **Occurrences:** 1
- **Context:** `# Pydantic Input Models`
- **See:** [tools.py docs](./tools_docs.md)

### `inputs`
- **Occurrences:** 30
- **Context:** `async def generate_renovation_rendering(tool_context: ToolContext, inputs: GenerateRenovationRenderi...`
- **See:** [tools.py docs](./tools_docs.md)

### `insp_filename`
- **Occurrences:** 5
- **Context:** `insp_filename = get_latest_reference_image_filename(tool_context)`
- **See:** [tools.py docs](./tools_docs.md)

### `inspiration`
- **Occurrences:** 10
- **Context:** `"""Get information about all reference images (current room/inspiration) uploaded in the session."""`
- **See:** [tools.py docs](./tools_docs.md)

### `inspiration_1`
- **Occurrences:** 1
- **Context:** `artifact_name: Name to save the artifact as (e.g., "current_room_1", "inspiration_1")`
- **See:** [tools.py docs](./tools_docs.md)

### `inspiration_artifact`
- **Occurrences:** 1
- **Context:** `tool_context.state["inspiration_artifact"] = artifact_name`
- **See:** [tools.py docs](./tools_docs.md)

### `inspiration_image`
- **Occurrences:** 4
- **Context:** `inspiration_image: str = Field(default=None, description="Optional: filename of an inspiration image...`
- **See:** [tools.py docs](./tools_docs.md)

### `inspiration_part`
- **Occurrences:** 3
- **Context:** `inspiration_part = await load_reference_image(tool_context, insp_filename)`
- **See:** [tools.py docs](./tools_docs.md)

### `int`
- **Occurrences:** 3
- **Context:** `def get_next_version_number(tool_context: ToolContext, asset_name: str) -> int:`
- **See:** [tools.py docs](./tools_docs.md)

### `interior`
- **Occurrences:** 4
- **Context:** `Create a highly detailed, photorealistic prompt for generating an interior design image.`
- **See:** [tools.py docs](./tools_docs.md)

### `items`
- **Occurrences:** 2
- **Context:** `for asset_name, current_version in asset_versions.items():`
- **See:** [tools.py docs](./tools_docs.md)

### `iterative`
- **Occurrences:** 1
- **Context:** `This tool allows iterative improvements to the rendered image, such as`
- **See:** [tools.py docs](./tools_docs.md)


## J

### `join`
- **Occurrences:** 2
- **Context:** `return "\n".join(info_lines)`
- **See:** [tools.py docs](./tools_docs.md)


## K

### `kitchen_modern_farmhouse`
- **Occurrences:** 1
- **Context:** `asset_name: str = Field(default="renovation_rendering", description="Base name for the rendering (wi...`
- **See:** [tools.py docs](./tools_docs.md)


## L

### `Lists`
- **Occurrences:** 2
- **Context:** `"""Lists all renovation renderings created in this session."""`
- **See:** [tools.py docs](./tools_docs.md)

### `Load`
- **Occurrences:** 2
- **Context:** `"""Load a reference image artifact by filename."""`
- **See:** [tools.py docs](./tools_docs.md)

### `Loading`
- **Occurrences:** 4
- **Context:** `logger.error(f"Error loading reference image {filename}: {e}")`
- **See:** [tools.py docs](./tools_docs.md)

### `Log`
- **Occurrences:** 2
- **Context:** `# Log any text responses`
- **See:** [tools.py docs](./tools_docs.md)

### `last_generated_rendering`
- **Occurrences:** 2
- **Context:** `tool_context.state["last_generated_rendering"] = artifact_filename`
- **See:** [tools.py docs](./tools_docs.md)

### `later`
- **Occurrences:** 1
- **Context:** `Saves an uploaded image as a named artifact for later use in editing.`
- **See:** [tools.py docs](./tools_docs.md)

### `latest`
- **Occurrences:** 5
- **Context:** `info_lines.append(f"  • {asset_name}: {total_versions} version(s), latest is v{current_version} ({la...`
- **See:** [tools.py docs](./tools_docs.md)

### `latest_filename`
- **Occurrences:** 2
- **Context:** `latest_filename = tool_context.state.get("asset_filenames", {}).get(asset_name, "Unknown")`
- **See:** [tools.py docs](./tools_docs.md)

### `latest_reference_image`
- **Occurrences:** 1
- **Context:** `return tool_context.state.get("latest_reference_image")`
- **See:** [tools.py docs](./tools_docs.md)

### `layout`
- **Occurrences:** 5
- **Context:** `prompt: str = Field(..., description="A detailed description of the renovated space to generate. Inc...`
- **See:** [tools.py docs](./tools_docs.md)

### `len`
- **Occurrences:** 1
- **Context:** `total_versions = len(history)`
- **See:** [tools.py docs](./tools_docs.md)

### `level`
- **Occurrences:** 1
- **Context:** `- Specific camera angle (wide-angle, eye-level perspective)`
- **See:** [tools.py docs](./tools_docs.md)

### `light`
- **Occurrences:** 1
- **Context:** `- Realistic lighting (natural light from windows, fixture types)`
- **See:** [tools.py docs](./tools_docs.md)

### `lighting`
- **Occurrences:** 3
- **Context:** `prompt: str = Field(..., description="A detailed description of the renovated space to generate. Inc...`
- **See:** [tools.py docs](./tools_docs.md)

### `lights`
- **Occurrences:** 1
- **Context:** `prompt: str = Field(..., description="The prompt describing the desired changes (e.g., 'make cabinet...`
- **See:** [tools.py docs](./tools_docs.md)

### `like`
- **Occurrences:** 1
- **Context:** `asset_name: str = Field(default="renovation_rendering", description="Base name for the rendering (wi...`
- **See:** [tools.py docs](./tools_docs.md)

### `list`
- **Occurrences:** 1
- **Context:** `# Maintain a list of all versions for this asset`
- **See:** [tools.py docs](./tools_docs.md)

### `list_reference_images`
- **Occurrences:** 1
- **Context:** `async def list_reference_images(tool_context: ToolContext) -> str:`
- **See:** [tools.py docs](./tools_docs.md)

### `list_renovation_renderings`
- **Occurrences:** 1
- **Context:** `async def list_renovation_renderings(tool_context: ToolContext) -> str:`
- **See:** [tools.py docs](./tools_docs.md)

### `lists`
- **Occurrences:** 2
- **Context:** `"""Lists all renovation renderings created in this session."""`
- **See:** [tools.py docs](./tools_docs.md)

### `load`
- **Occurrences:** 2
- **Context:** `"""Load a reference image artifact by filename."""`
- **See:** [tools.py docs](./tools_docs.md)

### `load_artifact`
- **Occurrences:** 2
- **Context:** `loaded_part = await tool_context.load_artifact(filename)`
- **See:** [tools.py docs](./tools_docs.md)

### `load_dotenv`
- **Occurrences:** 2
- **Context:** `from dotenv import load_dotenv`
- **See:** [tools.py docs](./tools_docs.md)

### `load_reference_image`
- **Occurrences:** 4
- **Context:** `async def load_reference_image(tool_context: ToolContext, filename: str):`
- **See:** [tools.py docs](./tools_docs.md)

### `loaded`
- **Occurrences:** 1
- **Context:** `logger.info(f"Successfully loaded reference image: {filename}")`
- **See:** [tools.py docs](./tools_docs.md)

### `loaded_image_part`
- **Occurrences:** 3
- **Context:** `loaded_image_part = await tool_context.load_artifact(inputs.artifact_filename)`
- **See:** [tools.py docs](./tools_docs.md)

### `loaded_part`
- **Occurrences:** 3
- **Context:** `loaded_part = await tool_context.load_artifact(filename)`
- **See:** [tools.py docs](./tools_docs.md)

### `loading`
- **Occurrences:** 4
- **Context:** `logger.error(f"Error loading reference image {filename}: {e}")`
- **See:** [tools.py docs](./tools_docs.md)

### `log`
- **Occurrences:** 2
- **Context:** `# Log any text responses`
- **See:** [tools.py docs](./tools_docs.md)

### `logger`
- **Occurrences:** 24
- **Context:** `logger = logging.getLogger(__name__)`
- **See:** [tools.py docs](./tools_docs.md)

### `logging`
- **Occurrences:** 3
- **Context:** `import logging`
- **See:** [tools.py docs](./tools_docs.md)


## M

### `Maintain`
- **Occurrences:** 1
- **Context:** `# Maintain a list of all versions for this asset`
- **See:** [tools.py docs](./tools_docs.md)

### `Management`
- **Occurrences:** 1
- **Context:** `# Helper Functions for Asset Version Management`
- **See:** [tools.py docs](./tools_docs.md)

### `Model`
- **Occurrences:** 9
- **Context:** `model="gemini-2.5-flash",`
- **See:** [tools.py docs](./tools_docs.md)

### `Models`
- **Occurrences:** 4
- **Context:** `# Pydantic Input Models`
- **See:** [tools.py docs](./tools_docs.md)

### `maintain`
- **Occurrences:** 1
- **Context:** `# Maintain a list of all versions for this asset`
- **See:** [tools.py docs](./tools_docs.md)

### `make`
- **Occurrences:** 2
- **Context:** `prompt: str = Field(..., description="The prompt describing the desired changes (e.g., 'make cabinet...`
- **See:** [tools.py docs](./tools_docs.md)

### `management`
- **Occurrences:** 1
- **Context:** `# Helper Functions for Asset Version Management`
- **See:** [tools.py docs](./tools_docs.md)

### `materials`
- **Occurrences:** 3
- **Context:** `prompt: str = Field(..., description="A detailed description of the renovated space to generate. Inc...`
- **See:** [tools.py docs](./tools_docs.md)

### `mentioned`
- **Occurrences:** 1
- **Context:** `- Exact colors and materials mentioned`
- **See:** [tools.py docs](./tools_docs.md)

### `message`
- **Occurrences:** 2
- **Context:** `Success message with the artifact filename`
- **See:** [tools.py docs](./tools_docs.md)

### `model`
- **Occurrences:** 9
- **Context:** `model="gemini-2.5-flash",`
- **See:** [tools.py docs](./tools_docs.md)

### `models`
- **Occurrences:** 4
- **Context:** `# Pydantic Input Models`
- **See:** [tools.py docs](./tools_docs.md)

### `more`
- **Occurrences:** 1
- **Context:** `return "No rendering was generated. Please try again with a more detailed prompt."`
- **See:** [tools.py docs](./tools_docs.md)

### `most`
- **Occurrences:** 3
- **Context:** `"""Get the filename of the most recently uploaded reference image."""`
- **See:** [tools.py docs](./tools_docs.md)


## N

### `Name`
- **Occurrences:** 5
- **Context:** `"""Get the next version number for a given asset name."""`
- **See:** [tools.py docs](./tools_docs.md)

### `Note`
- **Occurrences:** 1
- **Context:** `# Note: This assumes image_data is already in the right format`
- **See:** [tools.py docs](./tools_docs.md)

### `name`
- **Occurrences:** 5
- **Context:** `"""Get the next version number for a given asset name."""`
- **See:** [tools.py docs](./tools_docs.md)

### `named`
- **Occurrences:** 1
- **Context:** `Saves an uploaded image as a named artifact for later use in editing.`
- **See:** [tools.py docs](./tools_docs.md)

### `names`
- **Occurrences:** 1
- **Context:** `asset_name: str = Field(default="renovation_rendering", description="Base name for the rendering (wi...`
- **See:** [tools.py docs](./tools_docs.md)

### `natural`
- **Occurrences:** 1
- **Context:** `- Realistic lighting (natural light from windows, fixture types)`
- **See:** [tools.py docs](./tools_docs.md)

### `new`
- **Occurrences:** 1
- **Context:** `asset_name: str = Field(default=None, description="Optional: specify asset name for the new version ...`
- **See:** [tools.py docs](./tools_docs.md)

### `next`
- **Occurrences:** 1
- **Context:** `"""Get the next version number for a given asset name."""`
- **See:** [tools.py docs](./tools_docs.md)

### `next_version`
- **Occurrences:** 2
- **Context:** `next_version = current_version + 1`
- **See:** [tools.py docs](./tools_docs.md)

### `not`
- **Occurrences:** 15
- **Context:** `if "asset_versions" not in tool_context.state:`
- **See:** [tools.py docs](./tools_docs.md)

### `note`
- **Occurrences:** 1
- **Context:** `# Note: This assumes image_data is already in the right format`
- **See:** [tools.py docs](./tools_docs.md)

### `now`
- **Occurrences:** 1
- **Context:** `return f"✅ Image saved as artifact: {artifact_name} (type: {image_type}). This can now be used for e...`
- **See:** [tools.py docs](./tools_docs.md)

### `nsaved`
- **Occurrences:** 2
- **Context:** `return f"✅ Renovation rendering generated successfully!\n\nSaved as: **{artifact_filename}** (versio...`
- **See:** [tools.py docs](./tools_docs.md)

### `nthe`
- **Occurrences:** 1
- **Context:** `return f"✅ Rendering edited successfully!\n\nSaved as: **{edited_artifact_filename}** (version {vers...`
- **See:** [tools.py docs](./tools_docs.md)

### `nthis`
- **Occurrences:** 1
- **Context:** `return f"✅ Renovation rendering generated successfully!\n\nSaved as: **{artifact_filename}** (versio...`
- **See:** [tools.py docs](./tools_docs.md)

### `number`
- **Occurrences:** 1
- **Context:** `"""Get the next version number for a given asset name."""`
- **See:** [tools.py docs](./tools_docs.md)

### `nuse`
- **Occurrences:** 1
- **Context:** `base_rewrite_prompt += "\nUse the provided reference image(s) as inspiration for style, layout, or v...`
- **See:** [tools.py docs](./tools_docs.md)


## O

### `Optional`
- **Occurrences:** 4
- **Context:** `current_room_photo: str = Field(default=None, description="Optional: filename of the current room ph...`
- **See:** [tools.py docs](./tools_docs.md)

### `Original`
- **Occurrences:** 1
- **Context:** `Original description: {inputs.prompt}`
- **See:** [tools.py docs](./tools_docs.md)

### `Output`
- **Occurrences:** 1
- **Context:** `base_rewrite_prompt += "\n\n**Important:** Output your prompt as a single detailed paragraph optimiz...`
- **See:** [tools.py docs](./tools_docs.md)

### `object`
- **Occurrences:** 2
- **Context:** `# Create a Part object from the inline data`
- **See:** [tools.py docs](./tools_docs.md)

### `occurred`
- **Occurrences:** 2
- **Context:** `return f"An error occurred while generating the rendering: {e}"`
- **See:** [tools.py docs](./tools_docs.md)

### `optimized`
- **Occurrences:** 1
- **Context:** `base_rewrite_prompt += "\n\n**Important:** Output your prompt as a single detailed paragraph optimiz...`
- **See:** [tools.py docs](./tools_docs.md)

### `optional`
- **Occurrences:** 4
- **Context:** `current_room_photo: str = Field(default=None, description="Optional: filename of the current room ph...`
- **See:** [tools.py docs](./tools_docs.md)

### `optionally`
- **Occurrences:** 1
- **Context:** `representations of renovation plans. It can optionally use current room photos`
- **See:** [tools.py docs](./tools_docs.md)

### `original`
- **Occurrences:** 1
- **Context:** `Original description: {inputs.prompt}`
- **See:** [tools.py docs](./tools_docs.md)

### `output`
- **Occurrences:** 1
- **Context:** `base_rewrite_prompt += "\n\n**Important:** Output your prompt as a single detailed paragraph optimiz...`
- **See:** [tools.py docs](./tools_docs.md)


## P

### `Part`
- **Occurrences:** 7
- **Context:** `content_parts = [types.Part.from_text(text=rewritten_prompt)]`
- **See:** [tools.py docs](./tools_docs.md)

### `Please`
- **Occurrences:** 2
- **Context:** `return "No rendering was generated. Please try again with a more detailed prompt."`
- **See:** [tools.py docs](./tools_docs.md)

### `Professional`
- **Occurrences:** 2
- **Context:** `Enhance this to be a professional interior photography prompt that includes:`
- **See:** [tools.py docs](./tools_docs.md)

### `Project`
- **Occurrences:** 1
- **Context:** `and wants to make it available for the Project Coordinator to edit.`
- **See:** [tools.py docs](./tools_docs.md)

### `Pydantic`
- **Occurrences:** 2
- **Context:** `from pydantic import BaseModel, Field`
- **See:** [tools.py docs](./tools_docs.md)

### `paragraph`
- **Occurrences:** 1
- **Context:** `base_rewrite_prompt += "\n\n**Important:** Output your prompt as a single detailed paragraph optimiz...`
- **See:** [tools.py docs](./tools_docs.md)

### `part`
- **Occurrences:** 7
- **Context:** `content_parts = [types.Part.from_text(text=rewritten_prompt)]`
- **See:** [tools.py docs](./tools_docs.md)

### `parts`
- **Occurrences:** 12
- **Context:** `# Build content parts`
- **See:** [tools.py docs](./tools_docs.md)

### `pendant`
- **Occurrences:** 1
- **Context:** `prompt: str = Field(..., description="The prompt describing the desired changes (e.g., 'make cabinet...`
- **See:** [tools.py docs](./tools_docs.md)

### `perspective`
- **Occurrences:** 1
- **Context:** `- Specific camera angle (wide-angle, eye-level perspective)`
- **See:** [tools.py docs](./tools_docs.md)

### `photo`
- **Occurrences:** 3
- **Context:** `current_room_photo: str = Field(default=None, description="Optional: filename of the current room ph...`
- **See:** [tools.py docs](./tools_docs.md)

### `photography`
- **Occurrences:** 2
- **Context:** `Enhance this to be a professional interior photography prompt that includes:`
- **See:** [tools.py docs](./tools_docs.md)

### `photorealistic`
- **Occurrences:** 4
- **Context:** `Generates a photorealistic rendering of a renovated space based on the design plan.`
- **See:** [tools.py docs](./tools_docs.md)

### `photos`
- **Occurrences:** 4
- **Context:** `info_lines = ["Available reference images (current room photos & inspiration):"]`
- **See:** [tools.py docs](./tools_docs.md)

### `plan`
- **Occurrences:** 2
- **Context:** `Generates a photorealistic rendering of a renovated space based on the design plan.`
- **See:** [tools.py docs](./tools_docs.md)

### `plans`
- **Occurrences:** 1
- **Context:** `representations of renovation plans. It can optionally use current room photos`
- **See:** [tools.py docs](./tools_docs.md)

### `please`
- **Occurrences:** 2
- **Context:** `return "No rendering was generated. Please try again with a more detailed prompt."`
- **See:** [tools.py docs](./tools_docs.md)

### `png`
- **Occurrences:** 1
- **Context:** `def create_versioned_filename(asset_name: str, version: int, file_extension: str = "png") -> str:`
- **See:** [tools.py docs](./tools_docs.md)

### `practice`
- **Occurrences:** 1
- **Context:** `# In practice, we'll get this from the message content`
- **See:** [tools.py docs](./tools_docs.md)

### `professional`
- **Occurrences:** 2
- **Context:** `Enhance this to be a professional interior photography prompt that includes:`
- **See:** [tools.py docs](./tools_docs.md)

### `project`
- **Occurrences:** 1
- **Context:** `and wants to make it available for the Project Coordinator to edit.`
- **See:** [tools.py docs](./tools_docs.md)

### `prompt`
- **Occurrences:** 12
- **Context:** `prompt: str = Field(..., description="A detailed description of the renovated space to generate. Inc...`
- **See:** [tools.py docs](./tools_docs.md)

### `provided`
- **Occurrences:** 1
- **Context:** `base_rewrite_prompt += "\nUse the provided reference image(s) as inspiration for style, layout, or v...`
- **See:** [tools.py docs](./tools_docs.md)

### `pydantic`
- **Occurrences:** 2
- **Context:** `from pydantic import BaseModel, Field`
- **See:** [tools.py docs](./tools_docs.md)


## Q

### `quality`
- **Occurrences:** 1
- **Context:** `- Professional interior design photography quality`
- **See:** [tools.py docs](./tools_docs.md)


## R

### `Realistic`
- **Occurrences:** 1
- **Context:** `- Realistic lighting (natural light from windows, fixture types)`
- **See:** [tools.py docs](./tools_docs.md)

### `Reference`
- **Occurrences:** 16
- **Context:** `"""Get information about all reference images (current room/inspiration) uploaded in the session."""`
- **See:** [tools.py docs](./tools_docs.md)

### `Rendering`
- **Occurrences:** 24
- **Context:** `asset_name: str = Field(default="renovation_rendering", description="Base name for the rendering (wi...`
- **See:** [tools.py docs](./tools_docs.md)

### `Renovation`
- **Occurrences:** 8
- **Context:** `return "No renovation renderings have been created yet."`
- **See:** [tools.py docs](./tools_docs.md)

### `Returns`
- **Occurrences:** 1
- **Context:** `Returns:`
- **See:** [tools.py docs](./tools_docs.md)

### `raise`
- **Occurrences:** 2
- **Context:** `raise ValueError("GEMINI_API_KEY or GOOGLE_API_KEY environment variable not set.")`
- **See:** [tools.py docs](./tools_docs.md)

### `ratio`
- **Occurrences:** 2
- **Context:** `aspect_ratio: str = Field(default="16:9", description="The desired aspect ratio, e.g., '1:1', '16:9'...`
- **See:** [tools.py docs](./tools_docs.md)

### `realistic`
- **Occurrences:** 1
- **Context:** `- Realistic lighting (natural light from windows, fixture types)`
- **See:** [tools.py docs](./tools_docs.md)

### `recent`
- **Occurrences:** 2
- **Context:** `inspiration_image: str = Field(default=None, description="Optional: filename of an inspiration image...`
- **See:** [tools.py docs](./tools_docs.md)

### `recently`
- **Occurrences:** 1
- **Context:** `"""Get the filename of the most recently uploaded reference image."""`
- **See:** [tools.py docs](./tools_docs.md)

### `ref_filename`
- **Occurrences:** 5
- **Context:** `ref_filename = get_latest_reference_image_filename(tool_context)`
- **See:** [tools.py docs](./tools_docs.md)

### `reference`
- **Occurrences:** 16
- **Context:** `"""Get information about all reference images (current room/inspiration) uploaded in the session."""`
- **See:** [tools.py docs](./tools_docs.md)

### `reference_image_filename`
- **Occurrences:** 4
- **Context:** `reference_image_filename: str = Field(default=None, description="Optional: filename of a reference i...`
- **See:** [tools.py docs](./tools_docs.md)

### `reference_image_part`
- **Occurrences:** 5
- **Context:** `reference_image_part = None`
- **See:** [tools.py docs](./tools_docs.md)

### `reference_images`
- **Occurrences:** 9
- **Context:** `reference_images = tool_context.state.get("reference_images", {})`
- **See:** [tools.py docs](./tools_docs.md)

### `references`
- **Occurrences:** 1
- **Context:** `and inspiration images as references.`
- **See:** [tools.py docs](./tools_docs.md)

### `refinements`
- **Occurrences:** 1
- **Context:** `Edits an existing renovation rendering based on feedback or refinements.`
- **See:** [tools.py docs](./tools_docs.md)

### `rendered`
- **Occurrences:** 1
- **Context:** `This tool allows iterative improvements to the rendered image, such as`
- **See:** [tools.py docs](./tools_docs.md)

### `rendering`
- **Occurrences:** 24
- **Context:** `asset_name: str = Field(default="renovation_rendering", description="Base name for the rendering (wi...`
- **See:** [tools.py docs](./tools_docs.md)

### `renderings`
- **Occurrences:** 3
- **Context:** `return "No renovation renderings have been created yet."`
- **See:** [tools.py docs](./tools_docs.md)

### `renovated`
- **Occurrences:** 3
- **Context:** `prompt: str = Field(..., description="A detailed description of the renovated space to generate. Inc...`
- **See:** [tools.py docs](./tools_docs.md)

### `renovation`
- **Occurrences:** 8
- **Context:** `return "No renovation renderings have been created yet."`
- **See:** [tools.py docs](./tools_docs.md)

### `renovation_rendering`
- **Occurrences:** 2
- **Context:** `asset_name: str = Field(default="renovation_rendering", description="Base name for the rendering (wi...`
- **See:** [tools.py docs](./tools_docs.md)

### `representations`
- **Occurrences:** 1
- **Context:** `representations of renovation plans. It can optionally use current room photos`
- **See:** [tools.py docs](./tools_docs.md)

### `response`
- **Occurrences:** 2
- **Context:** `logger.info(f"Model response: {chunk.text}")`
- **See:** [tools.py docs](./tools_docs.md)

### `response_modalities`
- **Occurrences:** 2
- **Context:** `response_modalities=[`
- **See:** [tools.py docs](./tools_docs.md)

### `responses`
- **Occurrences:** 2
- **Context:** `# Log any text responses`
- **See:** [tools.py docs](./tools_docs.md)

### `returns`
- **Occurrences:** 1
- **Context:** `Returns:`
- **See:** [tools.py docs](./tools_docs.md)

### `rewritten_prompt`
- **Occurrences:** 3
- **Context:** `rewritten_prompt = rewritten_prompt_response.text`
- **See:** [tools.py docs](./tools_docs.md)

### `rewritten_prompt_response`
- **Occurrences:** 2
- **Context:** `rewritten_prompt_response = client.models.generate_content(`
- **See:** [tools.py docs](./tools_docs.md)

### `right`
- **Occurrences:** 1
- **Context:** `# Note: This assumes image_data is already in the right format`
- **See:** [tools.py docs](./tools_docs.md)

### `role`
- **Occurrences:** 2
- **Context:** `role="user",`
- **See:** [tools.py docs](./tools_docs.md)

### `room`
- **Occurrences:** 9
- **Context:** `"""Get information about all reference images (current room/inspiration) uploaded in the session."""`
- **See:** [tools.py docs](./tools_docs.md)


## S

### `Save`
- **Occurrences:** 4
- **Context:** `# Save the image as an artifact`
- **See:** [tools.py docs](./tools_docs.md)

### `Saved`
- **Occurrences:** 4
- **Context:** `logger.info(f"Saved rendering as artifact '{artifact_filename}' (version {version})")`
- **See:** [tools.py docs](./tools_docs.md)

### `Saves`
- **Occurrences:** 1
- **Context:** `Saves an uploaded image as a named artifact for later use in editing.`
- **See:** [tools.py docs](./tools_docs.md)

### `Spatial`
- **Occurrences:** 1
- **Context:** `- Spatial layout and dimensions`
- **See:** [tools.py docs](./tools_docs.md)

### `Specific`
- **Occurrences:** 1
- **Context:** `- Specific camera angle (wide-angle, eye-level perspective)`
- **See:** [tools.py docs](./tools_docs.md)

### `Starting`
- **Occurrences:** 2
- **Context:** `logger.info("Starting renovation rendering generation")`
- **See:** [tools.py docs](./tools_docs.md)

### `Store`
- **Occurrences:** 2
- **Context:** `# Store in session state`
- **See:** [tools.py docs](./tools_docs.md)

### `Success`
- **Occurrences:** 1
- **Context:** `Success message with the artifact filename`
- **See:** [tools.py docs](./tools_docs.md)

### `Successfully`
- **Occurrences:** 3
- **Context:** `logger.info(f"Successfully loaded reference image: {filename}")`
- **See:** [tools.py docs](./tools_docs.md)

### `save`
- **Occurrences:** 4
- **Context:** `# Save the image as an artifact`
- **See:** [tools.py docs](./tools_docs.md)

### `save_artifact`
- **Occurrences:** 3
- **Context:** `version = await tool_context.save_artifact(`
- **See:** [tools.py docs](./tools_docs.md)

### `save_uploaded_image_as_artifact`
- **Occurrences:** 1
- **Context:** `async def save_uploaded_image_as_artifact(`
- **See:** [tools.py docs](./tools_docs.md)

### `saved`
- **Occurrences:** 4
- **Context:** `logger.info(f"Saved rendering as artifact '{artifact_filename}' (version {version})")`
- **See:** [tools.py docs](./tools_docs.md)

### `saves`
- **Occurrences:** 1
- **Context:** `Saves an uploaded image as a named artifact for later use in editing.`
- **See:** [tools.py docs](./tools_docs.md)

### `saving`
- **Occurrences:** 6
- **Context:** `logger.error(f"Error saving artifact: {e}")`
- **See:** [tools.py docs](./tools_docs.md)

### `session`
- **Occurrences:** 6
- **Context:** `"""Get information about all asset versions in the session."""`
- **See:** [tools.py docs](./tools_docs.md)

### `set`
- **Occurrences:** 2
- **Context:** `raise ValueError("GEMINI_API_KEY or GOOGLE_API_KEY environment variable not set.")`
- **See:** [tools.py docs](./tools_docs.md)

### `shows`
- **Occurrences:** 1
- **Context:** `return f"✅ Renovation rendering generated successfully!\n\nSaved as: **{artifact_filename}** (versio...`
- **See:** [tools.py docs](./tools_docs.md)

### `single`
- **Occurrences:** 1
- **Context:** `base_rewrite_prompt += "\n\n**Important:** Output your prompt as a single detailed paragraph optimiz...`
- **See:** [tools.py docs](./tools_docs.md)

### `space`
- **Occurrences:** 3
- **Context:** `prompt: str = Field(..., description="A detailed description of the renovated space to generate. Inc...`
- **See:** [tools.py docs](./tools_docs.md)

### `spatial`
- **Occurrences:** 1
- **Context:** `- Spatial layout and dimensions`
- **See:** [tools.py docs](./tools_docs.md)

### `specific`
- **Occurrences:** 1
- **Context:** `- Specific camera angle (wide-angle, eye-level perspective)`
- **See:** [tools.py docs](./tools_docs.md)

### `specified`
- **Occurrences:** 1
- **Context:** `# Handle reference image if specified`
- **See:** [tools.py docs](./tools_docs.md)

### `specify`
- **Occurrences:** 1
- **Context:** `asset_name: str = Field(default=None, description="Optional: specify asset name for the new version ...`
- **See:** [tools.py docs](./tools_docs.md)

### `split`
- **Occurrences:** 1
- **Context:** `base_name = inputs.artifact_filename.split('_v')[0] if '_v' in inputs.artifact_filename else "renova...`
- **See:** [tools.py docs](./tools_docs.md)

### `starting`
- **Occurrences:** 2
- **Context:** `logger.info("Starting renovation rendering generation")`
- **See:** [tools.py docs](./tools_docs.md)

### `state`
- **Occurrences:** 28
- **Context:** `asset_versions = tool_context.state.get("asset_versions", {})`
- **See:** [tools.py docs](./tools_docs.md)

### `store`
- **Occurrences:** 2
- **Context:** `# Store in session state`
- **See:** [tools.py docs](./tools_docs.md)

### `str`
- **Occurrences:** 27
- **Context:** `def get_next_version_number(tool_context: ToolContext, asset_name: str) -> int:`
- **See:** [tools.py docs](./tools_docs.md)

### `structure`
- **Occurrences:** 1
- **Context:** `current_room_photo: str = Field(default=None, description="Optional: filename of the current room ph...`
- **See:** [tools.py docs](./tools_docs.md)

### `style`
- **Occurrences:** 3
- **Context:** `prompt: str = Field(..., description="A detailed description of the renovated space to generate. Inc...`
- **See:** [tools.py docs](./tools_docs.md)

### `success`
- **Occurrences:** 1
- **Context:** `Success message with the artifact filename`
- **See:** [tools.py docs](./tools_docs.md)

### `successfully`
- **Occurrences:** 3
- **Context:** `logger.info(f"Successfully loaded reference image: {filename}")`
- **See:** [tools.py docs](./tools_docs.md)

### `such`
- **Occurrences:** 1
- **Context:** `This tool allows iterative improvements to the rendered image, such as`
- **See:** [tools.py docs](./tools_docs.md)


## T

### `TEXT`
- **Occurrences:** 13
- **Context:** `rewritten_prompt = rewritten_prompt_response.text`
- **See:** [tools.py docs](./tools_docs.md)

### `Texture`
- **Occurrences:** 1
- **Context:** `- Texture and finish details`
- **See:** [tools.py docs](./tools_docs.md)

### `This`
- **Occurrences:** 10
- **Context:** `# Maintain a list of all versions for this asset`
- **See:** [tools.py docs](./tools_docs.md)

### `Tool`
- **Occurrences:** 6
- **Context:** `# Image Generation Tool`
- **See:** [tools.py docs](./tools_docs.md)

### `ToolContext`
- **Occurrences:** 12
- **Context:** `from google.adk.tools import ToolContext`
- **See:** [tools.py docs](./tools_docs.md)

### `Tools`
- **Occurrences:** 2
- **Context:** `from google.adk.tools import ToolContext`
- **See:** [tools.py docs](./tools_docs.md)

### `Track`
- **Occurrences:** 1
- **Context:** `# Track in state`
- **See:** [tools.py docs](./tools_docs.md)

### `Type`
- **Occurrences:** 5
- **Context:** `image_type = info.get("type", "reference")`
- **See:** [tools.py docs](./tools_docs.md)

### `text`
- **Occurrences:** 13
- **Context:** `rewritten_prompt = rewritten_prompt_response.text`
- **See:** [tools.py docs](./tools_docs.md)

### `texture`
- **Occurrences:** 1
- **Context:** `- Texture and finish details`
- **See:** [tools.py docs](./tools_docs.md)

### `that`
- **Occurrences:** 1
- **Context:** `Enhance this to be a professional interior photography prompt that includes:`
- **See:** [tools.py docs](./tools_docs.md)

### `this`
- **Occurrences:** 10
- **Context:** `# Maintain a list of all versions for this asset`
- **See:** [tools.py docs](./tools_docs.md)

### `tool`
- **Occurrences:** 6
- **Context:** `# Image Generation Tool`
- **See:** [tools.py docs](./tools_docs.md)

### `tool_context`
- **Occurrences:** 53
- **Context:** `def get_next_version_number(tool_context: ToolContext, asset_name: str) -> int:`
- **See:** [tools.py docs](./tools_docs.md)

### `toolcontext`
- **Occurrences:** 12
- **Context:** `from google.adk.tools import ToolContext`
- **See:** [tools.py docs](./tools_docs.md)

### `tools`
- **Occurrences:** 2
- **Context:** `from google.adk.tools import ToolContext`
- **See:** [tools.py docs](./tools_docs.md)

### `total_versions`
- **Occurrences:** 2
- **Context:** `total_versions = len(history)`
- **See:** [tools.py docs](./tools_docs.md)

### `track`
- **Occurrences:** 1
- **Context:** `# Track in state`
- **See:** [tools.py docs](./tools_docs.md)

### `tracking`
- **Occurrences:** 3
- **Context:** `"""Update the version tracking for an asset."""`
- **See:** [tools.py docs](./tools_docs.md)

### `try`
- **Occurrences:** 9
- **Context:** `try:`
- **See:** [tools.py docs](./tools_docs.md)

### `type`
- **Occurrences:** 5
- **Context:** `image_type = info.get("type", "reference")`
- **See:** [tools.py docs](./tools_docs.md)

### `types`
- **Occurrences:** 10
- **Context:** `from google.genai import types`
- **See:** [tools.py docs](./tools_docs.md)


## U

### `Unknown`
- **Occurrences:** 2
- **Context:** `latest_filename = tool_context.state.get("asset_filenames", {}).get(asset_name, "Unknown")`
- **See:** [tools.py docs](./tools_docs.md)

### `Update`
- **Occurrences:** 3
- **Context:** `"""Update the version tracking for an asset."""`
- **See:** [tools.py docs](./tools_docs.md)

### `Use`
- **Occurrences:** 6
- **Context:** `asset_name: str = Field(default="renovation_rendering", description="Base name for the rendering (wi...`
- **See:** [tools.py docs](./tools_docs.md)

### `Using`
- **Occurrences:** 3
- **Context:** `logger.info(f"Using current room photo: {inputs.current_room_photo}")`
- **See:** [tools.py docs](./tools_docs.md)

### `Utility`
- **Occurrences:** 1
- **Context:** `# Utility Tools`
- **See:** [tools.py docs](./tools_docs.md)

### `unknown`
- **Occurrences:** 2
- **Context:** `latest_filename = tool_context.state.get("asset_filenames", {}).get(asset_name, "Unknown")`
- **See:** [tools.py docs](./tools_docs.md)

### `update`
- **Occurrences:** 3
- **Context:** `"""Update the version tracking for an asset."""`
- **See:** [tools.py docs](./tools_docs.md)

### `update_asset_version`
- **Occurrences:** 3
- **Context:** `def update_asset_version(tool_context: ToolContext, asset_name: str, version: int, filename: str) ->...`
- **See:** [tools.py docs](./tools_docs.md)

### `updated`
- **Occurrences:** 1
- **Context:** `return f"✅ Rendering edited successfully!\n\nSaved as: **{edited_artifact_filename}** (version {vers...`
- **See:** [tools.py docs](./tools_docs.md)

### `upload`
- **Occurrences:** 2
- **Context:** `inspiration_image: str = Field(default=None, description="Optional: filename of an inspiration image...`
- **See:** [tools.py docs](./tools_docs.md)

### `uploaded`
- **Occurrences:** 9
- **Context:** `"""Get information about all reference images (current room/inspiration) uploaded in the session."""`
- **See:** [tools.py docs](./tools_docs.md)

### `uploaded_images`
- **Occurrences:** 3
- **Context:** `if "uploaded_images" not in tool_context.state:`
- **See:** [tools.py docs](./tools_docs.md)

### `use`
- **Occurrences:** 6
- **Context:** `asset_name: str = Field(default="renovation_rendering", description="Base name for the rendering (wi...`
- **See:** [tools.py docs](./tools_docs.md)

### `used`
- **Occurrences:** 2
- **Context:** `This tool is used when the Visual Assessor detects an uploaded image`
- **See:** [tools.py docs](./tools_docs.md)

### `user`
- **Occurrences:** 2
- **Context:** `role="user",`
- **See:** [tools.py docs](./tools_docs.md)

### `uses`
- **Occurrences:** 1
- **Context:** `This tool uses Gemini 2.5 Flash's image generation capabilities to create visual`
- **See:** [tools.py docs](./tools_docs.md)

### `using`
- **Occurrences:** 3
- **Context:** `logger.info(f"Using current room photo: {inputs.current_room_photo}")`
- **See:** [tools.py docs](./tools_docs.md)

### `utility`
- **Occurrences:** 1
- **Context:** `# Utility Tools`
- **See:** [tools.py docs](./tools_docs.md)


## V

### `ValueError`
- **Occurrences:** 2
- **Context:** `raise ValueError("GEMINI_API_KEY or GOOGLE_API_KEY environment variable not set.")`
- **See:** [tools.py docs](./tools_docs.md)

### `Version`
- **Occurrences:** 36
- **Context:** `# Helper Functions for Asset Version Management`
- **See:** [tools.py docs](./tools_docs.md)

### `Visual`
- **Occurrences:** 3
- **Context:** `This tool uses Gemini 2.5 Flash's image generation capabilities to create visual`
- **See:** [tools.py docs](./tools_docs.md)

### `valueerror`
- **Occurrences:** 2
- **Context:** `raise ValueError("GEMINI_API_KEY or GOOGLE_API_KEY environment variable not set.")`
- **See:** [tools.py docs](./tools_docs.md)

### `variable`
- **Occurrences:** 2
- **Context:** `raise ValueError("GEMINI_API_KEY or GOOGLE_API_KEY environment variable not set.")`
- **See:** [tools.py docs](./tools_docs.md)

### `version`
- **Occurrences:** 36
- **Context:** `# Helper Functions for Asset Version Management`
- **See:** [tools.py docs](./tools_docs.md)

### `versioned`
- **Occurrences:** 4
- **Context:** `"""Create a versioned filename for an asset."""`
- **See:** [tools.py docs](./tools_docs.md)

### `versions`
- **Occurrences:** 2
- **Context:** `# Maintain a list of all versions for this asset`
- **See:** [tools.py docs](./tools_docs.md)

### `visual`
- **Occurrences:** 3
- **Context:** `This tool uses Gemini 2.5 Flash's image generation capabilities to create visual`
- **See:** [tools.py docs](./tools_docs.md)


## W

### `wants`
- **Occurrences:** 1
- **Context:** `and wants to make it available for the Project Coordinator to edit.`
- **See:** [tools.py docs](./tools_docs.md)

### `warning`
- **Occurrences:** 1
- **Context:** `logger.warning(f"Reference image not found: {filename}")`
- **See:** [tools.py docs](./tools_docs.md)

### `was`
- **Occurrences:** 2
- **Context:** `return "No rendering was generated. Please try again with a more detailed prompt."`
- **See:** [tools.py docs](./tools_docs.md)

### `when`
- **Occurrences:** 1
- **Context:** `This tool is used when the Visual Assessor detects an uploaded image`
- **See:** [tools.py docs](./tools_docs.md)

### `while`
- **Occurrences:** 2
- **Context:** `return f"An error occurred while generating the rendering: {e}"`
- **See:** [tools.py docs](./tools_docs.md)

### `wide`
- **Occurrences:** 1
- **Context:** `- Specific camera angle (wide-angle, eye-level perspective)`
- **See:** [tools.py docs](./tools_docs.md)

### `will`
- **Occurrences:** 1
- **Context:** `asset_name: str = Field(default="renovation_rendering", description="Base name for the rendering (wi...`
- **See:** [tools.py docs](./tools_docs.md)

### `windows`
- **Occurrences:** 1
- **Context:** `- Realistic lighting (natural light from windows, fixture types)`
- **See:** [tools.py docs](./tools_docs.md)


## Y

### `yet`
- **Occurrences:** 2
- **Context:** `return "No renovation renderings have been created yet."`
- **See:** [tools.py docs](./tools_docs.md)

### `your`
- **Occurrences:** 3
- **Context:** `base_rewrite_prompt += "\n\n**Important:** Output your prompt as a single detailed paragraph optimiz...`
- **See:** [tools.py docs](./tools_docs.md)


## _

### `__name__`
- **Occurrences:** 1
- **Context:** `logger = logging.getLogger(__name__)`
- **See:** [tools.py docs](./tools_docs.md)

### `_history`
- **Occurrences:** 2
- **Context:** `asset_history_key = f"{asset_name}_history"`
- **See:** [tools.py docs](./tools_docs.md)

