import { ExamScheduleComponent } from './exam-schedule/exam-schedule.component';
import { LecturesComponent } from './lectures/lectures.component';
import { Page404Component } from '../authentication/page404/page404.component';
import { Route } from '@angular/router';
import { DashboardComponent } from './dashboard/dashboard.component';
import { LeaveRequestComponent } from './leave-request/leave-request.component';
import { SettingsComponent } from './settings/settings.component';
import { MyClassesComponent } from './my-classes/my-classes.component';
import { SubjectsTaughtComponent } from './subjects-taught/subjects-taught.component';
import { AboutTeacherComponent } from 'app/admin/teachers/about-teacher/about-teacher.component';

export const TEACHER_ROUTE: Route[] = [
  {
    path: 'dashboard',
    component: DashboardComponent,
  },
  {
    path: 'lectures',
    component: LecturesComponent,
  },
  {
    path: 'leave-request',
    component: LeaveRequestComponent,
  },
  {
    path: 'exam-schedule',
    component: ExamScheduleComponent,
  },
  {
    path: 'settings',
    component: SettingsComponent,
  },
  {
    path: 'my-classes',
    component: MyClassesComponent,
  },
  {
    path: 'subjects-taught',
    component: SubjectsTaughtComponent,
  },
  {
    path: 'profile',
    component: AboutTeacherComponent,
  },
  { path: '**', component: Page404Component },
];
