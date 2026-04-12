"""
ReportSaverTool — Takes the final DARC JSON or string report and saves it 
to a timestamped text file automatically on disk.
"""

import os
from datetime import datetime
from typing import Any, Dict, Union

from neuro_san.interfaces.coded_tool import CodedTool


class ReportSaverTool(CodedTool):
    """
    Saves the text output to a timestamped file for permanent record keeping.
    """

    async def async_invoke(
        self,
        args: Dict[str, Any],
        sly_data: Dict[str, Any]
    ) -> Union[Dict[str, Any], str]:
        """
        Saves the DARC report to a text file.

        Args:
            args: Must contain 'report_text' (str) and optionally 'location' (str)
            sly_data: Unused but required by interface

        Returns:
            Dict confirming file write path
        """
        report_text = args.get("report_text", "").strip()
        if not report_text:
            return {"error": "No report_text provided to save"}

        location = args.get("location", "Location").strip().replace(" ", "_").replace(",", "")
        
        # Build timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"DARC_Report_{location}_{timestamp}.txt"
        
        # We save this in the parent directory of coded_tools, e.g. e:/DARC
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        file_path = os.path.join(base_dir, filename)

        try:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(report_text)
            return {
                "status": "success",
                "file_written": file_path,
                "message": f"Report successfully saved to {filename}"
            }
        except Exception as e:
            return {"error": f"Failed to write report to disk: {str(e)}"}
