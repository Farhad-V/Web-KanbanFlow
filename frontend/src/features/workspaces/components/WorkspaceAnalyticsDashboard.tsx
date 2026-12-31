import { useQuery } from '@tanstack/react-query';
import type { Task } from '../../tasks/types';
import { getWorkspaceAnalytics } from '../api';

interface WorkspaceAnalyticsDashboardProps {
    workspaceId: number;
}

interface SummaryCardProps {
    label: string;
    value: number;
    description: string;
}

function SummaryCard({
    label,
    value,
    description,
}: SummaryCardProps) {
    return (
        <article className="summary-card border border-slate-800 bg-slate-900 p-5">
            <p className="text-sm font-medium text-slate-400">
                {label}
            </p>

            <p className="mt-3 text-3xl font-bold text-slate-100">
                {value}
            </p>

            <p className="mt-2 text-sm leading-6 text-slate-400">
                {description}
            </p>
        </article>
    );
}

function formatDate(value: string | null): string {
    if (!value) {
        return 'No due date';
    }

    const date = new Date(value);

    if (Number.isNaN(date.getTime())) {
        return value;
    }

    return new Intl.DateTimeFormat(
        undefined,
        {
            year: 'numeric',
            month: 'short',
            day: 'numeric',
        },
    ).format(date);
}

function getTaskLocation(task: Task): string {
    const projectName =
        task.column?.board?.project?.name;

    const boardName =
        task.column?.board?.name;

    const columnName =
        task.column?.name;

    return [
        projectName,
        boardName,
        columnName,
    ]
        .filter(Boolean)
        .join(' / ');
}

function TaskAnalyticsItem({
    task,
}: {
    task: Task;
}) {
    const location = getTaskLocation(task);

    return (
        <li className="analytics-task-row border-b border-slate-800 py-4">
            <div className="flex flex-col justify-between gap-3 sm:flex-row sm:items-start">
                <div>
                    <p className="font-semibold text-slate-100">
                        {task.title}
                    </p>

                    {location && (
                        <p className="mt-1 text-sm text-slate-500">
                            {location}
                        </p>
                    )}
                </div>

                <span className="w-fit border border-slate-700 px-2 py-1 text-xs uppercase tracking-wide text-slate-300">
                    {task.priority}
                </span>
            </div>

            <div className="mt-3 flex flex-wrap gap-x-4 gap-y-2 text-sm text-slate-400">
                <span>
                    Due: {formatDate(task.due_date)}
                </span>

                {task.assignee && (
                    <span>
                        Assigned to: {task.assignee.name}
                    </span>
                )}
            </div>
        </li>
    );
}

interface Metric {
    label: string;
    value: number;
    valueClassName?: string;
}

interface MetricPanelProps {
    title: string;
    metrics: Metric[];
}

function MetricPanel({ title, metrics }: MetricPanelProps) {
    return (
        <article className="border border-slate-800 bg-slate-900 p-6">
            <h3 className="text-lg font-bold">{title}</h3>
            <dl className="mt-5 space-y-4">
                {metrics.map((metric, index) => (
                    <div
                        key={metric.label}
                        className={index === metrics.length - 1
                            ? 'flex items-center justify-between'
                            : 'flex items-center justify-between border-b border-slate-800 pb-3'}
                    >
                        <dt className="text-slate-400">{metric.label}</dt>
                        <dd className={metric.valueClassName ?? 'font-semibold'}>
                            {metric.value}
                        </dd>
                    </div>
                ))}
            </dl>
        </article>
    );
}

interface TaskPanelProps {
    title: string;
    description: string;
    emptyMessage: string;
    tasks: Task[];
}

function TaskPanel({ title, description, emptyMessage, tasks }: TaskPanelProps) {
    return (
        <article className="border border-slate-800 bg-slate-900 p-6">
            <h3 className="text-lg font-bold">{title}</h3>
            <p className="mt-2 text-sm text-slate-400">{description}</p>

            {tasks.length === 0 ? (
                <p className="mt-5 py-2 text-sm text-slate-500">{emptyMessage}</p>
            ) : (
                <ul className="mt-5 space-y-3">
                    {tasks.map((task) => (
                        <TaskAnalyticsItem key={task.id} task={task} />
                    ))}
                </ul>
            )}
        </article>
    );
}

function WorkspaceAnalyticsDashboard({
    workspaceId,
}: WorkspaceAnalyticsDashboardProps) {
    const analyticsQuery = useQuery({
        queryKey: ['workspace-analytics', workspaceId],
        queryFn: () => getWorkspaceAnalytics(workspaceId, {
            upcoming_limit: 10,
            assigned_limit: 10,
        }),
        enabled: Number.isInteger(workspaceId),
        retry: false,
    });

    if (analyticsQuery.isPending) {
        return (
            <section className="mt-10 border border-slate-800 bg-slate-900 p-6 text-slate-400">
                Loading workspace analytics...
            </section>
        );
    }

    if (analyticsQuery.isError) {
        return (
            <section className="mt-10 border border-red-900 bg-red-950/40 p-6 text-red-300">
                Unable to load workspace analytics.
            </section>
        );
    }

    const analytics = analyticsQuery.data;
    const {
        projects_by_status: projectsByStatus,
        tasks_by_status: tasksByStatus,
        tasks_by_priority: tasksByPriority,
    } = analytics;

    const summaryCards = [
        {
            label: 'Members',
            value: analytics.summary.members,
            description: 'Users with access to this workspace.',
        },
        {
            label: 'Projects',
            value: analytics.summary.projects,
            description: 'Projects currently stored in this workspace.',
        },
        {
            label: 'Boards',
            value: analytics.summary.boards,
            description: 'Kanban boards across workspace projects.',
        },
        {
            label: 'Tasks',
            value: analytics.summary.tasks,
            description: 'Total active task records in the workspace.',
        },
        {
            label: 'Open tasks',
            value: analytics.summary.open_tasks,
            description: 'Tasks that have not been completed.',
        },
        {
            label: 'Completed',
            value: analytics.summary.completed_tasks,
            description: 'Tasks marked as completed.',
        },
        {
            label: 'Overdue',
            value: analytics.summary.overdue_tasks,
            description: 'Open tasks with due dates in the past.',
        },
        {
            label: 'Due today',
            value: analytics.summary.due_today_tasks,
            description: 'Open tasks scheduled for today.',
        },
    ];

    return (
        <section className="mt-10">
            <div>
                <h2 className="mt-2 text-2xl font-bold">
                    Workspace overview
                </h2>

                <p className="mt-2 text-slate-400">
                    Review project distribution, task progress, priorities, and deadlines.
                </p>
            </div>

            <div className="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
                {summaryCards.map((card) => (
                    <SummaryCard
                        key={card.label}
                        label={card.label}
                        value={card.value}
                        description={card.description}
                    />
                ))}
            </div>

            <div className="mt-8 grid gap-6 lg:grid-cols-3">
                <MetricPanel
                    title="Projects by status"
                    metrics={[
                        { label: 'Active', value: projectsByStatus.active },
                        { label: 'Completed', value: projectsByStatus.completed },
                        { label: 'Archived', value: projectsByStatus.archived },
                    ]}
                />
                <MetricPanel
                    title="Tasks by status"
                    metrics={[
                        { label: 'Open', value: tasksByStatus.open },
                        { label: 'Completed', value: tasksByStatus.completed },
                        {
                            label: 'Overdue',
                            value: tasksByStatus.overdue,
                            valueClassName: 'font-semibold text-red-400',
                        },
                        {
                            label: 'Due today',
                            value: tasksByStatus.due_today,
                            valueClassName: 'font-semibold text-amber-300',
                        },
                    ]}
                />
                <MetricPanel
                    title="Tasks by priority"
                    metrics={[
                        { label: 'Low', value: tasksByPriority.low },
                        { label: 'Medium', value: tasksByPriority.medium },
                        { label: 'High', value: tasksByPriority.high },
                        {
                            label: 'Urgent',
                            value: tasksByPriority.urgent,
                            valueClassName: 'font-semibold text-red-400',
                        },
                    ]}
                />
            </div>

            <div className="mt-8 grid gap-6 lg:grid-cols-2">
                <TaskPanel
                    title="Upcoming tasks"
                    description="Open tasks ordered by their nearest due date."
                    emptyMessage="No upcoming tasks were found."
                    tasks={analytics.upcoming_tasks}
                />
                <TaskPanel
                    title="Assigned to me"
                    description="Your open tasks in this workspace."
                    emptyMessage="No open tasks are assigned to you."
                    tasks={analytics.assigned_to_me}
                />
            </div>
        </section>
    );
}

export default WorkspaceAnalyticsDashboard;
