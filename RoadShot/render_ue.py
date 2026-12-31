# SPDX-License-Identifier: MIT
"""MRQ requires the editor's event loop until the completion delegate fires."""
import unreal as ue


def finished(executor,success):
    print('LOOP_RENDER_DONE',success,flush=True)
    ue.SystemLibrary.quit_editor()


manager = ue.get_editor_subsystem(ue.MoviePipelineQueueSubsystem)
active = manager.get_queue()
if active.get_jobs():
    raise RuntimeError('use a new editor process with no queued jobs')
source, = ue.load_asset('/Game/LoopLab/Frame').get_jobs()
job = active.allocate_new_job(ue.MoviePipelineExecutorJob)
job.job_name = source.job_name
job.map = source.map
job.sequence = source.sequence
job.set_configuration(source.get_configuration())
executor = ue.MoviePipelinePIEExecutor()
executor.on_executor_finished_delegate.add_callable(finished)
manager.render_queue_with_executor_instance(executor)
