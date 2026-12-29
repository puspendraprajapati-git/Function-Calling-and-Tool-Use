import json

from calculator.functions import (
    add,
    subtract,
    multiply,
    divide,
    power
)


# Register approved Python functions
available_functions = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
    "power": power
}


def execute_tool(tool_call):

    try:
        # Get function name requested by LLM
        function_name = tool_call.function.name

        # Get JSON arguments
        arguments = json.loads(
            tool_call.function.arguments
        )

        # Check whether function is approved
        if function_name not in available_functions:
            return {
                "success": False,
                "error": "Unknown function"
            }

        # Check argument structure
        if not isinstance(arguments, dict):
            return {
                "success": False,
                "error": "Arguments must be a JSON object"
            }

        # Get actual Python function
        function = available_functions[function_name]

        # Execute function
        result = function(**arguments)

        return {
            "success": True,
            "function": function_name,
            "arguments": arguments,
            "result": result
        }

    except json.JSONDecodeError:
        return {
            "success": False,
            "error": "Invalid JSON arguments"
        }

    except (TypeError, ValueError) as error:
        return {
            "success": False,
            "error": str(error)
        }

    except Exception:
        return {
            "success": False,
            "error": "Unexpected tool execution error"
        }
