from bpy.types import Operator
from .. import communicator

class CopyServerAddress(Operator):
    """Copy the running server port to the clipboard"""
    bl_idname = "leap_operator.copy_server_address"
    bl_label = "Copy server address"

    def execute(self, context):
        port = communicator.server_port
        if not port:
            self.report({"ERROR"}, "Server is not running")
            return {"CANCELLED"}
        context.window_manager.clipboard = str(port)
        self.report({"INFO"}, "Copied server port to clipboard: {}".format(port))
        return {"FINISHED"}
