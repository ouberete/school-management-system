import { Component, OnInit, ViewChild } from '@angular/core';
import { MatTableDataSource } from '@angular/material/table';
import { MatPaginator } from '@angular/material/paginator';
import { MatSort } from '@angular/material/sort';
import { SelectionModel } from '@angular/cdk/collections';

export interface SubjectTaught {
  id: number;
  subjectName: string;
  class: string;
  totalStudents: number;
}

const SUBJECTS_TAUGHT_DATA: SubjectTaught[] = [
  {
    id: 1,
    subjectName: 'Mathematics',
    class: 'Class 1A, Class 1B',
    totalStudents: 60,
  },
  {
    id: 2,
    subjectName: 'Physics',
    class: 'Class 2A, Class 2B',
    totalStudents: 55,
  },
  { id: 3, subjectName: 'Chemistry', class: 'Class 3A', totalStudents: 45 },
  {
    id: 4,
    subjectName: 'Biology',
    class: 'Class 4A, Class 4B',
    totalStudents: 70,
  },
];

import { MatCheckboxModule } from '@angular/material/checkbox';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { MatMenuModule } from '@angular/material/menu';
import { MatSortModule } from '@angular/material/sort';
import { MatTableModule } from '@angular/material/table';
import { MatPaginatorModule } from '@angular/material/paginator';
import { MatTooltipModule } from '@angular/material/tooltip';
import { BreadcrumbComponent } from '@shared/components/breadcrumb/breadcrumb.component';
import { NgClass } from '@angular/common';
import { FeatherIconsComponent } from '@shared/components/feather-icons/feather-icons.component';

@Component({
  selector: 'app-subjects-taught',
  templateUrl: './subjects-taught.component.html',
  styleUrls: ['./subjects-taught.component.scss'],
  standalone: true,
  imports: [
    BreadcrumbComponent,
    MatTableModule,
    MatPaginatorModule,
    MatSortModule,
    MatCheckboxModule,
    MatButtonModule,
    MatIconModule,
    MatMenuModule,
    MatTooltipModule,
    NgClass,
    FeatherIconsComponent,
  ],
})
export class SubjectsTaughtComponent implements OnInit {
  displayedColumns: string[] = [
    'select',
    'subjectName',
    'class',
    'totalStudents',
    'actions',
  ];
  dataSource = new MatTableDataSource<SubjectTaught>(SUBJECTS_TAUGHT_DATA);
  selection = new SelectionModel<SubjectTaught>(true, []);

  @ViewChild(MatPaginator) paginator!: MatPaginator;
  @ViewChild(MatSort) sort!: MatSort;

  ngOnInit() {
    this.dataSource.paginator = this.paginator;
    this.dataSource.sort = this.sort;
  }

  applyFilter(event: Event) {
    const filterValue = (event.target as HTMLInputElement).value;
    this.dataSource.filter = filterValue.trim().toLowerCase();

    if (this.dataSource.paginator) {
      this.dataSource.paginator.firstPage();
    }
  }

  /** Whether the number of selected elements matches the total number of rows. */
  isAllSelected() {
    const numSelected = this.selection.selected.length;
    const numRows = this.dataSource.data.length;
    return numSelected === numRows;
  }

  /** Selects all rows if they are not all selected; otherwise clear selection. */
  masterToggle() {
    this.isAllSelected()
      ? this.selection.clear()
      : this.dataSource.data.forEach((row) => this.selection.select(row));
  }

  /** The label for the checkbox on the passed row */
  checkboxLabel(row?: SubjectTaught): string {
    if (!row) {
      return `${this.isAllSelected() ? 'select' : 'deselect'} all`;
    }
    return `${this.selection.isSelected(row) ? 'deselect' : 'select'} row ${
      row.id + 1
    }`;
  }

  refresh() {
    // Implement refresh logic here, e.g., refetch data
  }

  exportExcel() {
    // Implement export to Excel logic here
  }
}
