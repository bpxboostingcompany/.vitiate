namespace Vitiate.Windows;

public enum LifecycleState
{
    Stopped,
    Starting,
    Ready,
    Running,
    Pausing,
    Paused,
    Resuming,
    Stopping,
    Error,
    Recovering
}

public sealed record ProcessHealth(
    int ProcessId,
    bool Responding,
    bool HasExited,
    TimeSpan? CpuTime);
