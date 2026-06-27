# %%
from downloader import DownloadTSE
# %%

downloader = DownloadTSE()
downloader.download_years(range(2000, 2025, 2))
# %%
